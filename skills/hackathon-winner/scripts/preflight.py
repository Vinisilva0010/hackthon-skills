#!/usr/bin/env python3
"""Check a hackathon repository and submission before sending. Standard library only.

Usage:
  preflight.py REPO [--submission submission.json] [--start YYYY-MM-DD]
               [--end YYYY-MM-DD] [--check-links]

Exit code: 0 no FAIL, 1 at least one FAIL, 2 bad usage.
Secret values are never printed. The scan finds common formats only, so a clean
result does not prove that there are no secrets.
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

SECRET_PATTERNS = {
    "private key block": re.compile(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----"),
    "Solana keypair array": re.compile(r"\[\s*(?:\d{1,3}\s*,\s*){63}\d{1,3}\s*\]"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})\b"),
    "API key with sk- prefix": re.compile(r"\bsk-[A-Za-z0-9_-]{24,}"),
    "Google API key": re.compile(r"\bAIza[0-9A-Za-z_-]{35}"),
    "hex private key assignment": re.compile(
        r"(?i)private_?key[\"']?\s*[:=]\s*[\"']?(?:0x)?[0-9a-f]{64}\b"),
    "password in a database URL": re.compile(
        r"\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis)://[^\s:/@]+:(?![<$*{])[^\s@/]{6,}@"
        r"(?!localhost|127\.0\.0\.1)"),
}
ENV_FILE = re.compile(r"(^|/)\.env(?!\.(?:example|sample|template)$)(\.[^/]+)?$")
PLACEHOLDER = re.compile(r"(?i)\blorem ipsum\b|\bTODO\b|\bTBD\b|\bcoming soon\b|your-(?:project|link|video|url)")
LOCAL_URL = re.compile(r"https?://(?:localhost|127\.0\.0\.1)")
MAX_FILE = 2_000_000


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, message):
        self.items.append((level, message))

    @property
    def failed(self):
        return any(level == "FAIL" for level, _ in self.items)


def git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True,
                            encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "git failed")
    return result.stdout


def find_secrets(text):
    return [name for name, pattern in SECRET_PATTERNS.items() if pattern.search(text)]


def check_files(repo, report):
    files = [f for f in git(repo, "ls-files", "-z").split("\0") if f]
    if not files:
        report.add("FAIL", "no tracked files")
        return
    clean = True
    for name in files:
        path = repo / name
        if ENV_FILE.search(name):
            report.add("FAIL", f"environment file is tracked: {name}")
            clean = False
        if path.is_symlink() or not path.is_file():
            continue
        if path.stat().st_size > MAX_FILE:
            report.add("WARN", f"not scanned for secrets, over 2 MB: {name}")
            continue
        for kind in find_secrets(path.read_text(encoding="utf-8", errors="replace")):
            report.add("FAIL", f"possible {kind} in {name}")
            clean = False
    if clean:
        report.add("PASS", "no common secret format in tracked files")
    root = {f.lower() for f in files if "/" not in f}
    if any(f.startswith(("license", "licence", "copying")) for f in root):
        report.add("PASS", "licence file present")
    else:
        report.add("WARN", "no licence file at the root; check whether the event requires one")


def check_history(repo, report, start, end):
    try:
        git(repo, "rev-parse", "HEAD")
    except RuntimeError:
        report.add("FAIL", "repository has no commits")
        return
    if git(repo, "rev-parse", "--is-shallow-repository").strip() == "true":
        report.add("WARN", "shallow clone: history checks are incomplete")
    # Reads one commit at a time so that a large history stays small in memory.
    found = set()
    commits = git(repo, "rev-list", "--all").split()
    for commit in commits:
        for kind in find_secrets(git(repo, "show", "--format=", "--unified=0", commit)):
            found.add((kind, commit[:8]))
    for name in set(git(repo, "log", "--all", "--format=", "--name-only").splitlines()):
        if ENV_FILE.search(name):
            report.add("FAIL", f"environment file exists in history: {name}; revoke its keys")
    for kind, commit in sorted(found):
        report.add("FAIL", f"possible {kind} in history, commit {commit}; revoke it if real")
    if not found:
        report.add("PASS", "no common secret format in history")

    lines = git(repo, "log", "--format=%aI").splitlines()
    dates = [dt.datetime.fromisoformat(line).date() for line in lines]
    report.add("PASS", f"{len(dates)} commits, {min(dates)} to {max(dates)}")
    if len(dates) < 5:
        report.add("WARN", "fewer than 5 commits; some events reject work without real history")
    if start and min(dates) < start:
        report.add("WARN", f"commits exist before {start}; confirm the prior-work rule and disclose it")
    if end and max(dates) > end:
        report.add("WARN", f"commits exist after {end}; confirm the freeze rule")
    if git(repo, "status", "--porcelain").strip():
        report.add("WARN", "uncommitted changes: judges will not see them")
    try:
        ahead = int(git(repo, "rev-list", "--count", "@{upstream}..HEAD"))
        if ahead:
            report.add("FAIL", f"{ahead} commit(s) not pushed")
    except RuntimeError:
        report.add("WARN", "current branch has no upstream; confirm that the code is pushed")


def check_readme(repo, report):
    readme = next((p for p in sorted(repo.iterdir()) if p.name.lower() in
                   ("readme.md", "readme", "readme.txt", "readme.rst")), None)
    if readme is None:
        report.add("FAIL", "no README at the root")
        return
    text = readme.read_text(encoding="utf-8", errors="replace")
    topics = {
        "how to run it": r"\b(install|setup|getting started|quick ?start|run)\b",
        "how to test it": r"\btests?\b",
        "limits or security": r"\b(limitations?|known limits?|security|not audited)\b",
        "AI use": r"\b(AI|LLM|Claude|Codex|ChatGPT|Copilot|Cursor|Gemini)\b",
        "a link": r"https?://",
    }
    missing = [topic for topic, pattern in topics.items() if not re.search(pattern, text, re.I)]
    if missing:
        report.add("WARN", f"README does not seem to cover: {', '.join(missing)}")
    else:
        report.add("PASS", "README covers the basic topics")
    if PLACEHOLDER.search(text):
        report.add("FAIL", "README contains placeholder text")


def filled(value):
    return str(value or "").strip()


def check_submission(data, report, repo_links):
    links = list(repo_links)
    for field in data.get("fields", []):
        name, text = field["name"], filled(field.get("text"))
        if not text:
            report.add("FAIL" if field.get("required") else "WARN", f"field is empty: {name}")
            continue
        if PLACEHOLDER.search(text):
            report.add("FAIL", f"placeholder text in field: {name}")
        if field.get("max_chars") and len(text) > field["max_chars"]:
            report.add("FAIL", f"{name}: {len(text)} characters, limit {field['max_chars']}")
        if field.get("max_words") and len(text.split()) > field["max_words"]:
            report.add("FAIL", f"{name}: {len(text.split())} words, limit {field['max_words']}")
    for video in data.get("videos", []):
        name, seconds = video["name"], video.get("seconds") or 0
        if not filled(video.get("url")):
            if video.get("required"):
                report.add("FAIL", f"video link is empty: {name}")
            continue
        if seconds <= 0:
            report.add("FAIL", f"{name}: video length was not filled in")
        elif seconds < (video.get("min_seconds") or 0):
            report.add("FAIL", f"{name}: {seconds} s, minimum {video['min_seconds']} s")
        elif video.get("max_seconds") and seconds > video["max_seconds"]:
            report.add("FAIL", f"{name}: {seconds} s, maximum {video['max_seconds']} s")
        else:
            report.add("PASS", f"{name}: video length is within limits")
    for link in data.get("links", []) + data.get("videos", []):
        url = filled(link.get("url"))
        if not url:
            if link.get("required") and link not in data.get("videos", []):
                report.add("FAIL", f"link is empty: {link['name']}")
        elif LOCAL_URL.match(url):
            report.add("FAIL", f"{link['name']} points to the local machine")
        elif not url.startswith("https://"):
            report.add("FAIL", f"{link['name']} is not an https link")
        else:
            links.append((link["name"], url))
    return links


def check_link(name, url, report):
    request = urllib.request.Request(url, headers={"User-Agent": "hackathon-preflight/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            report.add("PASS", f"{name} opens (HTTP {response.status}); still check it signed out")
    except urllib.error.HTTPError as error:
        level = "FAIL" if error.code in (404, 410) or error.code >= 500 else "WARN"
        report.add(level, f"{name} returned HTTP {error.code}")
    except (urllib.error.URLError, OSError, ValueError) as error:
        report.add("WARN", f"{name} could not be reached from here ({type(error).__name__})")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Hackathon submission check")
    parser.add_argument("repo", type=Path)
    parser.add_argument("--submission", type=Path)
    parser.add_argument("--start", type=dt.date.fromisoformat)
    parser.add_argument("--end", type=dt.date.fromisoformat)
    parser.add_argument("--check-links", action="store_true")
    args = parser.parse_args(argv)
    report, links = Report(), []
    try:
        root = Path(git(args.repo, "rev-parse", "--show-toplevel").strip())
        check_files(root, report)
        check_history(root, report, args.start, args.end)
        check_readme(root, report)
        if args.submission:
            data = json.loads(args.submission.read_text(encoding="utf-8"))
            links = check_submission(data, report, links)
        else:
            report.add("WARN", "no submission file given; form fields and videos were not checked")
    except (OSError, RuntimeError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.check_links:
        for name, url in links:
            check_link(name, url, report)
    for level in ("FAIL", "WARN", "PASS"):
        for item_level, message in report.items:
            if item_level == level:
                print(f"{level}  {message}")
    return 1 if report.failed else 0


if __name__ == "__main__":
    sys.exit(main())

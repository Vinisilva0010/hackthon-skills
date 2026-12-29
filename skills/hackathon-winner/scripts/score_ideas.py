#!/usr/bin/env python3
"""Rank hackathon ideas. Standard library only.

Usage: score_ideas.py ideas.json

Rules: a failed or missing elimination test removes the idea; a score without
evidence is capped at 2; ideas within 5 points of the leader count as a tie.
"""
import json
import sys

REQUIRED_TESTS = ("rules", "budget", "person", "today", "removal",
                  "demo", "reality", "retell", "harm")
CAP_WITHOUT_EVIDENCE = 2
TIE_MARGIN = 5.0


def evaluate(idea, weights):
    name = idea.get("name") or "unnamed"
    tests = idea.get("tests") or {}
    failed = [t for t in REQUIRED_TESTS if tests.get(t) is not True]
    scores = idea.get("scores") or {}
    unknown = sorted(set(scores) - set(weights))
    if unknown:
        raise ValueError(f"{name}: scores without a weight: {', '.join(unknown)}")
    total = 0.0
    capped = []
    for criterion, weight in weights.items():
        entry = scores.get(criterion)
        if entry is None:
            raise ValueError(f"{name}: missing score for '{criterion}'")
        score = entry.get("score")
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not 1 <= score <= 5:
            raise ValueError(f"{name}: '{criterion}' must be from 1 to 5")
        if not str(entry.get("evidence") or "").strip() and score > CAP_WITHOUT_EVIDENCE:
            capped.append(criterion)
            score = CAP_WITHOUT_EVIDENCE
        total += weight * (score - 1) / 4
    return {"name": name, "points": 100 * total / sum(weights.values()),
            "failed": failed, "capped": capped}


def rank(data):
    weights = data["weights"]
    if not weights or any(w <= 0 for w in weights.values()):
        raise ValueError("every weight must be above 0")
    if not data["ideas"]:
        raise ValueError("'ideas' is empty")
    results = [evaluate(i, weights) for i in data["ideas"]]
    alive = sorted((r for r in results if not r["failed"]),
                   key=lambda r: r["points"], reverse=True)
    return alive, [r for r in results if r["failed"]]


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as handle:
            alive, removed = rank(json.load(handle))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"error: {error!r}", file=sys.stderr)
        return 2
    for position, r in enumerate(alive, 1):
        tie = position > 1 and alive[0]["points"] - r["points"] <= TIE_MARGIN
        print(f"{position}. {r['name']}: {r['points']:.0f}/100{' (tie with the leader)' if tie else ''}")
        if r["capped"]:
            print(f"   capped at 2 for lack of evidence: {', '.join(r['capped'])}")
    for r in removed:
        print(f"REMOVED {r['name']}: failed or not answered: {', '.join(r['failed'])}")
    if not alive:
        print("No idea survived. Generate new candidates from evidence.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

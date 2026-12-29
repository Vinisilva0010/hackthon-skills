import contextlib
import copy
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "hackathon-winner"
sys.path.insert(0, str(SKILL / "scripts"))
import preflight  # noqa: E402
import score_ideas  # noqa: E402
import track_odds  # noqa: E402

GOOD_README = ("# Demo\nhttps://example.com\n## Install and run\n## Tests\n"
               "## Security and known limits\n## AI use: Claude\n")


class TrackOdds(unittest.TestCase):
    def test_base_rate(self):
        r = track_odds.analyse({"name": "a", "entries": 200, "prizes": [{"count": 10, "usd": 10000}]})
        self.assertAlmostEqual(r["base_rate"], 0.05)
        self.assertAlmostEqual(r["average_per_entry"], 500)

    def test_more_prizes_than_entries(self):
        r = track_odds.analyse({"name": "a", "entries": 2, "prizes": [{"count": 4, "usd": 100}]})
        self.assertEqual(r["base_rate"], 1.0)
        self.assertEqual(r["average_per_entry"], 100)

    def test_rejects_zero_entries(self):
        with self.assertRaises(ValueError):
            track_odds.analyse({"name": "a", "entries": 0, "prizes": [{"count": 1, "usd": 1}]})


class ScoreIdeas(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SKILL / "assets" / "ideas.json").read_text())

    def test_missing_evidence_is_capped(self):
        alive, _ = score_ideas.rank(self.data)
        self.assertEqual(alive[0]["capped"], ["first_users"])

    def test_failed_test_removes_even_a_perfect_idea(self):
        idea = copy.deepcopy(self.data["ideas"][0])
        idea["tests"]["rules"] = False
        for entry in idea["scores"].values():
            entry.update(score=5, evidence="x")
        self.data["ideas"] = [idea]
        alive, removed = score_ideas.rank(self.data)
        self.assertEqual(alive, [])
        self.assertEqual(removed[0]["failed"], ["rules"])

    def test_unanswered_test_removes(self):
        del self.data["ideas"][0]["tests"]["budget"]
        self.assertEqual(score_ideas.rank(self.data)[0], [])

    def test_range(self):
        for score, points in ((1, 0), (5, 100)):
            for entry in self.data["ideas"][0]["scores"].values():
                entry.update(score=score, evidence="x")
            self.assertAlmostEqual(score_ideas.rank(self.data)[0][0]["points"], points)

    def test_out_of_range(self):
        self.data["ideas"][0]["scores"]["difference"]["score"] = 9
        with self.assertRaises(ValueError):
            score_ideas.rank(self.data)


class Preflight(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / "repo"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.write("README.md", GOOD_README)
        self.write("LICENSE", "MIT")
        self.commit("first")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.repo), "-c", "user.name=t", "-c", "user.email=t@example.com",
                        "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)

    def write(self, name, text):
        (self.repo / name).write_text(text, encoding="utf-8")

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)

    def run_it(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = preflight.main([str(self.repo), *args])
        return code, out.getvalue()

    def submission(self, **changes):
        data = {"fields": [{"name": "Tagline", "text": "Short", "required": True, "max_chars": 10}],
                "videos": [{"name": "Pitch", "url": "https://example.com/v", "seconds": 170,
                            "min_seconds": 120, "max_seconds": 180, "required": True}],
                "links": [{"name": "Live", "url": "https://example.com", "required": True}]}
        data.update(changes)
        path = Path(self.tmp.name) / "submission.json"
        path.write_text(json.dumps(data))
        return str(path)

    def test_clean(self):
        code, out = self.run_it("--submission", self.submission())
        self.assertEqual(code, 0, out)

    def test_secret_deleted_but_in_history(self):
        secret = json.dumps([7] * 64)
        self.write("id.json", secret)
        self.commit("add")
        (self.repo / "id.json").unlink()
        self.commit("remove")
        code, out = self.run_it()
        self.assertEqual(code, 1)
        self.assertIn("Solana keypair array in history", out)
        self.assertNotIn(secret, out)

    def test_env_tracked_and_example_allowed(self):
        self.write(".env.example", "KEY=")
        self.commit("example")
        self.assertEqual(self.run_it()[0], 0)
        self.write(".env.local", "KEY=x")
        self.commit("env")
        self.assertEqual(self.run_it()[0], 1)

    def test_database_password(self):
        self.write("a.txt", "postgres" + "://user:" + "hunter2hunter2" + "@db.example.com/x")
        self.commit("db")
        code, out = self.run_it()
        self.assertEqual(code, 1)
        self.assertNotIn("hunter2", out)

    def test_video_and_field_limits(self):
        video = [{"name": "Pitch", "url": "https://example.com/v", "seconds": 181, "max_seconds": 180}]
        self.assertEqual(self.run_it("--submission", self.submission(videos=video))[0], 1)
        video[0].update(seconds=60, min_seconds=120)
        self.assertEqual(self.run_it("--submission", self.submission(videos=video))[0], 1)
        field = [{"name": "Tagline", "text": "x" * 11, "max_chars": 10}]
        self.assertEqual(self.run_it("--submission", self.submission(fields=field))[0], 1)

    def test_empty_template_fails(self):
        code, out = self.run_it("--submission", str(SKILL / "assets" / "submission.json"))
        self.assertEqual(code, 1)
        self.assertIn("video link is empty", out)

    def test_local_link(self):
        links = [{"name": "Live", "url": "http://localhost:3000", "required": True}]
        self.assertEqual(self.run_it("--submission", self.submission(links=links))[0], 1)

    def test_work_before_start_is_reported(self):
        _, out = self.run_it("--start", "2999-01-01")
        self.assertIn("prior-work rule", out)

    def test_placeholder_readme(self):
        self.write("README.md", GOOD_README + "TODO\n")
        self.commit("todo")
        self.assertEqual(self.run_it()[0], 1)

    def test_not_a_repository(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(preflight.main([self.tmp.name]), 2)


class SkillFiles(unittest.TestCase):
    def test_every_referenced_file_exists(self):
        import re
        for doc in [SKILL / "SKILL.md", *(SKILL / "references").glob("*.md")]:
            for ref in re.findall(r"`?((?:references|assets|scripts)/[\w.-]+)", doc.read_text()):
                self.assertTrue((SKILL / ref).exists(), f"{doc.name}: {ref}")


if __name__ == "__main__":
    unittest.main()

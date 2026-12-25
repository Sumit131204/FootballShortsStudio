import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
from unittest.mock import patch
import shorts_tracker as tracker


class StageApproval(unittest.TestCase):
    def setUp(self):
        studio = tempfile.TemporaryDirectory()
        self.addCleanup(studio.cleanup)
        root = Path(studio.name).resolve()
        change = patch.object(tracker, "ROOT", root)
        change.start()
        self.addCleanup(change.stop)
        self.episode = root / "episodes" / "example"
        self.episode.mkdir(parents=True)
        self.ledger = self.episode / "shorts-progress.jsonl"
        self.review = root / "preview.txt"
        self.review.write_text("version one")
        (root / "report.txt").write_text("checked")

    def call(self, action=None, n=1):
        args = ["tracker", "example"]
        if action:
            args.extend(["--"+action, str(n), "--note", "test only"])
            if action in ("submit", "complete"):
                args.extend(["--files", "preview.txt" if action == "submit" else "report.txt"])
        log = io.StringIO()
        with patch("sys.argv", args), redirect_stdout(log), redirect_stderr(log):
            tracker.main()
        return log.getvalue()

    def test_all_steps(self):
        for n in range(1, 8):
            self.call("submit", n)
            self.assertIn("awaiting user approval", self.call())
            self.call("approve", n)
            self.assertIn("finish internal checks", self.call())
            self.call("complete", n)
        self.assertIn("7/7", self.call())
        self.call("submit", 2)
        self.assertIn("1/7", self.call())
        self.assertRaises(SystemExit, self.call, "approve", 3)

    def test_no_skip_or_implicit_consent(self):
        self.assertRaises(SystemExit, self.call, "approve")
        self.assertRaises(SystemExit, self.call, "submit", 2)
        self.call("submit")
        self.assertRaises(SystemExit, self.call, "complete")
        self.call("block")
        self.assertRaises(SystemExit, self.call, "approve")

    def test_lesson_does_not_approve_or_reopen(self):
        self.call("submit")
        before = self.ledger.read_bytes()
        history = self.episode / "process-history.md"
        self.assertIn("submitted", history.read_text(encoding="utf-8"))
        with patch("sys.argv", ["tracker","example","--lesson","7","--note","Keep the phone still","--files","report.txt"]), redirect_stdout(io.StringIO()):
            tracker.main()
        self.assertEqual(before, self.ledger.read_bytes())
        self.assertIn("awaiting user approval", self.call())
        self.call("approve")
        self.call("complete")
        report = history.read_text(encoding="utf-8")
        for expected in ("Keep the phone still", "../../report.txt", "submitted", "approved", "complete"):
            self.assertIn(expected, report)
        self.assertRaises(SystemExit, self.call, "submit", 3)

    def test_version_changes(self):
        self.call("submit")
        self.review.write_text("new")
        self.assertRaises(SystemExit, self.call, "approve")
        self.call("submit")
        self.call("approve")
        self.review.write_text("newer")
        self.assertRaises(SystemExit, self.call, "complete")
        self.call("submit")
        self.call("approve")
        self.call("complete")
        self.review.write_text("latest")
        self.assertIn("recheck", self.call())
        self.assertRaises(SystemExit, self.call, "submit", 2)

    def test_legacy_history(self):
        line = json.dumps(dict(step=1, files={"preview.txt":tracker.digest("preview.txt")}))
        self.ledger.write_text(line+"\n")
        self.assertIn("1/7", self.call())
        self.assertRaises(SystemExit, self.call, "complete", 2)
        self.assertEqual(self.ledger.read_text(), line+"\n")


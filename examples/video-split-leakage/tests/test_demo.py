from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import subprocess
import sys
import unittest

from demo import Clip, compare, score


class DemoTests(unittest.TestCase):
    def test_report(self):
        output = StringIO()
        with redirect_stdout(output):
            compare()
        self.assertEqual(output.getvalue().splitlines(), [
            "Within recording: 80% on 60 clips, 12 shared recordings",
            "Unseen recording: 50% on 80 clips, 0 shared recordings",
        ])

    def test_unseen_id_uses_training_majority(self):
        train = [Clip(1, i, label) for i, label in enumerate(["a", "z", "z"])]
        self.assertEqual(score(train, [Clip(2, 0, "z")]), 1)

    def test_import_edition(self):
        root = Path(__file__).resolve().parents[3]
        subprocess.run([sys.executable, "tools/build_medium_html.py",
                        "video-split-leakage", "--check"], cwd=root, check=True)
        html = (root / "articles/video-split-leakage/index.html").read_text()
        self.assertEqual(html.count("<pre>"), 1)
        self.assertIn("<br>", html)
        self.assertNotIn("<pre></pre>", html)

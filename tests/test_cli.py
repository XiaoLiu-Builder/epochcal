import io
import sys
import pathlib
import unittest
from contextlib import redirect_stdout, redirect_stderr

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from epochcal.cli import main


class TestCli(unittest.TestCase):
    def run_cli(self, argv):
        buf, err = io.StringIO(), io.StringIO()
        with redirect_stdout(buf), redirect_stderr(err):
            code = main(argv)
        return code, buf.getvalue() + err.getvalue()

    def test_now(self):
        code, out = self.run_cli(["now", "--ms"])
        self.assertEqual(code, 0)
        self.assertIn("epoch:", out)

    def test_from_epoch(self):
        code, out = self.run_cli(["from-epoch", "1700000000"])
        self.assertEqual(code, 0)
        self.assertIn("2023", out)

    def test_from_epoch_relative(self):
        code, out = self.run_cli(["from-epoch", "1700000000", "--relative"])
        self.assertEqual(code, 0)
        self.assertIn("relative:", out)

    def test_to_epoch(self):
        code, out = self.run_cli(["to-epoch", "2024-01-01 00:00:00"])
        self.assertEqual(code, 0)
        self.assertTrue(out.strip().isdigit())

    def test_extract(self):
        code, out = self.run_cli(["extract", "seen 1700000000 twice 1700000000"])
        self.assertEqual(code, 0)
        self.assertIn("1700000000 ->", out)

    def test_invalid_epoch_returns_error(self):
        code, out = self.run_cli(["from-epoch", "abc"])
        self.assertEqual(code, 1)
        self.assertIn("epochcal:", out)


if __name__ == "__main__":
    unittest.main()

import datetime as dt
import sys
import pathlib
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from epochcal import convert


class TestDetectUnit(unittest.TestCase):
    def test_seconds(self):
        self.assertEqual(convert.detect_unit("1700000000"), "s")

    def test_milliseconds(self):
        self.assertEqual(convert.detect_unit("1700000000000"), "ms")

    def test_microseconds(self):
        self.assertEqual(convert.detect_unit("1700000000000000"), "us")

    def test_nanoseconds(self):
        self.assertEqual(convert.detect_unit("1700000000000000000"), "ns")

    def test_non_integer_raises(self):
        with self.assertRaises(ValueError):
            convert.detect_unit("not-a-number")


class TestEpochToSeconds(unittest.TestCase):
    def test_seconds_passthrough(self):
        self.assertEqual(convert.epoch_to_seconds("1700000000"), 1700000000.0)

    def test_milliseconds(self):
        self.assertEqual(convert.epoch_to_seconds("1700000000000"), 1700000000.0)

    def test_microseconds(self):
        self.assertEqual(convert.epoch_to_seconds("1700000000000000"), 1700000000.0)

    def test_nanoseconds(self):
        self.assertEqual(convert.epoch_to_seconds("1700000000000000000"), 1700000000.0)


class TestFormatEpoch(unittest.TestCase):
    def test_local_render_nonempty(self):
        text = convert.format_epoch(1700000000)
        self.assertTrue(text.strip())

    def test_utc_render_marker(self):
        text = convert.format_epoch(1700000000, utc=True)
        self.assertIn("UTC", text)


class TestParseDatetime(unittest.TestCase):
    def test_parse_space_separated(self):
        epoch = convert.parse_datetime("2024-01-01 00:00:00")
        self.assertIsInstance(epoch, float)
        self.assertGreater(epoch, 1_700_000_000)

    def test_parse_iso_t(self):
        epoch = convert.parse_datetime("2024-01-01T00:00:00")
        self.assertIsInstance(epoch, float)

    def test_bad_value_raises(self):
        with self.assertRaises(ValueError):
            convert.parse_datetime("yesterday")


class TestExtract(unittest.TestCase):
    def test_dedup_preserves_order(self):
        text = "a 1700000000 b 1700000000 c 1700000000000"
        self.assertEqual(
            convert.extract_timestamps(text), ["1700000000", "1700000000000"]
        )

    def test_empty_text(self):
        self.assertEqual(convert.extract_timestamps(""), [])


class TestHumanizeDelta(unittest.TestCase):
    def test_past_hour(self):
        now = dt.datetime.now().timestamp()
        phrase = convert.humanize_delta(now - 3600, now=now)
        self.assertIn("hour", phrase)
        self.assertNotIn("in", phrase)

    def test_future(self):
        now = dt.datetime.now().timestamp()
        phrase = convert.humanize_delta(now + 3600, now=now)
        self.assertIn("in", phrase)


if __name__ == "__main__":
    unittest.main()

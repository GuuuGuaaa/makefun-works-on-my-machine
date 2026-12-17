import tempfile
import unittest
from pathlib import Path

from main import EXCUSE, encode_entry, write_entry


class WriteEntryTests(unittest.TestCase):
    def test_writes_the_single_line_excuse(self):
        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "entry.txt"

            write_entry(output_path)

            self.assertEqual(output_path.read_bytes(), EXCUSE.encode("utf-8") + b"\n")
            self.assertLessEqual(len(EXCUSE), 280)

    def test_rejects_line_breaks_and_overlong_excuses(self):
        for line in ("first\nsecond", "first\rsecond", "first\u2028second"):
            with self.subTest(line=line), self.assertRaises(ValueError):
                encode_entry(line)

        with self.assertRaises(ValueError):
            encode_entry("x" * 281)


if __name__ == "__main__":
    unittest.main()

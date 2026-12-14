"""Checks for the entry text and main.py output. Run: python3 -P -s test_entry.py"""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from main import ENTRY_TEXT  # noqa: E402

REQUIRED = [
    "LOCK THE CHARACTER", "EVERY SHOT", "ONE VOICE", "POLISH", "IF IT BREAKS",
    "Sheet", "seed", "LoRA", "reference", "Negative", "voice", "Lip-sync",
    "Ambience", "music", "SFX", "upscale", "fps", "interpolate", "Export",
    "->", "[CHARACTER", "[ACTION", "[EXPRESSION: calm]", "[CAMERA: medium]",
    "[LIGHTING: soft day]", "[BACKGROUND", "[STYLE: flat 2D]", "Regenerate",
    "TTS/clone", "British", "never changed", "Record voice first", "LUFS",
]


class EntryTest(unittest.TestCase):
    def test_length(self):
        self.assertTrue(880 <= len(ENTRY_TEXT) <= 950, len(ENTRY_TEXT))
        ENTRY_TEXT.encode("utf-8")

    def test_required_parts(self):
        missing = [p for p in REQUIRED if p not in ENTRY_TEXT]
        self.assertEqual(missing, [])

    def test_main_writes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, OUTPUT_DIR=tmp)
            run = subprocess.run([sys.executable, str(HERE / "main.py")], env=env,
                                 capture_output=True, text=True, check=True)
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, ENTRY_TEXT)
            self.assertEqual(run.stdout.rstrip("\n"), ENTRY_TEXT)


if __name__ == "__main__":
    unittest.main(verbosity=2)




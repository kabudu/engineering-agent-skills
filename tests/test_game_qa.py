"""Exercise the portable mix checker with known-good and defective PCM samples."""
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import wave


SCRIPT = Path(__file__).resolve().parents[1] / "skills/game-qa/scripts/check_mix.py"


class MixChecks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "mix.wav"
        with wave.open(str(self.path), "wb") as w:
            w.setparams((2, 2, 12000, 0, "NONE", ""))
            w.writeframes(b"\0" * 48000)
            w.writeframes(struct.pack("<hh", 0, -16384) * 12000)
            w.writeframes(struct.pack("<hh", -32768, 0) + b"\0" * 47996)

    def check(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), str(self.path), *args],
                              capture_output=True, text=True)

    def test_silence_and_right_channel(self):
        r = self.check("--quiet", "0", "1", "-70", "--audible", "1", "2", "-7")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)[1]["rms"], [-120.0, -6.02])

    def test_transient_and_missing_cue_fail(self):
        r = self.check("--quiet", "2", "3", "-70", "--audible", "0", "1", "-50")
        self.assertEqual(r.returncode, 1)
        rows = json.loads(r.stdout)
        self.assertEqual(rows[0]["peak"], 0.0)
        self.assertFalse(any(row["passed"] for row in rows))

    def test_invalid_evidence(self):
        for args in ([], ["--quiet", "2", "4", "-20"], ["--quiet", "0", "1", "nan"]):
            self.assertEqual(self.check(*args).returncode, 2)
        self.path.write_bytes(self.path.read_bytes()[:-48])
        self.assertEqual(self.check("--quiet", "2", "3", "-20").returncode, 2)

"""Wall-clock checks for underspeed, stutters and missing intervals."""
from pathlib import Path
import runpy
import unittest


measure = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                             "skills/game-qa/scripts/check_frames.py"))["measure"]


def trace(values):
    now = 0
    for frame, dt in enumerate(values, 1):
        yield {"frame": str(frame), "previous_us": str(now), "post_us": str(now + dt)}
        now += dt


class Frames(unittest.TestCase):
    def check(self, values):
        return measure(trace(values), 59.5, 20, 50, 5)

    def test_clean(self):
        self.assertEqual(self.check([16667] * 300)["failures"], [])

    def test_even_but_slow(self):
        self.assertEqual(self.check([18182] * 300)["failures"], ["fps"])

    def test_single_hitch(self):
        result = self.check([16600] * 299 + [52000])
        self.assertEqual(result["failures"], ["maximum"])
        self.assertEqual(result["worst_frame"], 300)

    def test_repeated_stutter(self):
        self.assertEqual(self.check([12000, 22000] * 150)["failures"], ["fps", "p99"])

    def test_short(self):
        self.assertEqual(self.check([16667] * 30)["failures"], ["duration"])

    def test_bad_evidence(self):
        for values in ([], [0], [-1], [1, 1, 1]):
            rows = list(trace(values))
            if len(rows) == 3:
                rows.pop(1)
                rows[-1]["frame"] = "2"
            with self.assertRaises(ValueError):
                measure(rows, 59.5, 20, 50, 5)

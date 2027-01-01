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

    def test_burst_hidden_by_average(self):
        values = [16840] * 150 + [7000] * 5 + [16840] * 145
        self.assertEqual(self.check(values)["failures"], [])
        result = measure(trace(values), 59.5, 20, 50, 5, 60.5, short_ms=9, maximum_short_run=2)
        self.assertEqual(result["failures"], ["short_run"])
        self.assertEqual(result["short_intervals"], dict(below_ms=9, count=5, longest_run=5, first_frame=151))
        separated = measure(trace([8000, 9000, 8000]), 50, 20, 50, .01, short_ms=9, maximum_short_run=1)
        self.assertEqual(separated["failures"], [])
        self.assertEqual(separated["short_intervals"]["longest_run"], 1)
        for threshold, limit in [(None, 2), (9, None), (9, -1), (float("nan"), 2), (20, 2)]:
            with self.assertRaises(ValueError):
                measure(trace(values), 59.5, 20, 50, 5, short_ms=threshold, maximum_short_run=limit)

    def test_short(self):
        self.assertEqual(self.check([16667] * 30)["failures"], ["duration"])

    def test_entry_and_steady_frames(self):
        rows = list(trace([16667, 20500, 16000, 22000, 20000]))
        for row, room, crossing in zip(rows, "ABBAA", "01010"):
            row.update(scene=room, entry=crossing)
        baseline = measure(rows, 50, 20, 50, 0.08)
        report = measure(rows, 50, 20, 50, 0.08, group_by=["scene", "entry"])
        groups = report.pop("groups")
        self.assertEqual(report, baseline)
        self.assertEqual(report["failures"], ["p99"])
        self.assertEqual([g["frames"] for g in groups], [2, 1, 1, 1])
        self.assertEqual([g["above_p99_limit"] for g in groups], [0, 1, 0, 1])
        self.assertEqual(groups[0]["worst_frame"], 5)
        self.assertEqual(groups[3]["labels"], {"scene": "A", "entry": "1"})
        self.assertEqual(groups[3]["maximum_ms"], 22)

    def test_interrupted_capture(self):
        rows = list(trace([16667] * 300))
        for row in rows:
            row.update(focused="1", page="play")
        def run():
            return measure(rows, 59.5, 20, 50, 5, require=[("focused", "1"), ("page", "play")])
        self.assertEqual(run()["failures"], [])
        rows[17]["focused"] = "0"
        rows[18]["page"] = "pause"
        self.assertEqual(run()["failures"], ["focused", "page"])
        self.assertEqual(run()["violations"]["focused"], {"count": 1, "first_frame": 18})
        del rows[-1]["page"]
        with self.assertRaises(ValueError):
            run()

    def test_missing_group(self):
        for columns in (["scene"], ["entry"], ["entry", "entry"]):
            rows = list(trace([16667] * 3))
            for row in rows:
                row["entry"] = "0"
            if len(columns) == 1:
                rows[1]["entry"] = " "
            with self.assertRaises(ValueError):
                measure(rows, 59.5, 20, 50, 0.01, group_by=columns)

    def test_bad_evidence(self):
        for values in ([], [0], [-1], [1, 1, 1]):
            rows = list(trace(values))
            if len(rows) == 3:
                rows.pop(1)
                rows[-1]["frame"] = "2"
            with self.assertRaises(ValueError):
                measure(rows, 59.5, 20, 50, 5)


class FrameCLI(unittest.TestCase):
    def run_check(self, text):
        import subprocess
        import sys
        import tempfile
        script = Path(__file__).resolve().parents[1] / "skills/game-qa/scripts/check_frames.py"
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample.csv"
            path.write_text(text, encoding="utf-8")
            return subprocess.run([sys.executable, str(script), str(path),
                                   "--minimum-fps", "59.5", "--maximum-fps", "60.5",
                                   "--minimum-seconds", "1", "--p99-ms", "20", "--maximum-ms", "50"],
                                  text=True, capture_output=True)

    def test_cli_limits(self):
        import json
        for delta, expected in [(16667, 0), (8333, 1), (18182, 1)]:
            data = "frame,previous_us,post_us,scene\n" + "".join(
                f"{i+1},{i*delta},{(i+1)*delta},room\n" for i in range(150))
            result = self.run_check(data)
            self.assertEqual(result.returncode, expected, result.stderr)
            self.assertEqual(json.loads(result.stdout)["failures"], ["fps"] if expected else [])

    def test_cli_bad_headers_and_rows(self):
        for text in ["", "frame,previous_us\n1,0\n", "frame,previous_us,post_us\n1,x,5\n",
                     "frame,previous_us,post_us,post_us\n1,0,9999,10000\n"]:
            self.assertEqual(self.run_check(text).returncode, 2)

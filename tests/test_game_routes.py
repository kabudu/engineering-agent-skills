"""Small directed graphs with known outcomes."""
from pathlib import Path
import runpy
import unittest


check = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                          "skills/game-qa/scripts/check_routes.py"))["check"]


class Routes(unittest.TestCase):
    def graph(self, retry):
        return {"start": "a", "ends": ["end"],
                "edges": {"a": ["b", "end"], "b": ["c"], "c": retry, "end": []}}

    def test_return_loop(self):
        self.assertEqual(check(self.graph(["a"]))["stranded"], [])

    def test_stranded_cycle_despite_winning_route(self):
        result = check(self.graph(["b"]))
        self.assertEqual(result["stranded"], ["b", "c"])
        self.assertEqual(result["first_failure_path"], ["a", "b"])

    def test_unreachable(self):
        data = self.graph(["a"])
        data["edges"]["extra"] = ["end"]
        self.assertEqual(check(data)["unreachable"], ["extra"])

    def test_invalid_graph(self):
        for data in [{}, self.graph(["bad"]), self.graph("end"), self.graph([1])]:
            with self.assertRaises(ValueError):
                check(data)

"""Offline tests, no API key needed: python -m unittest"""
import unittest

from executor import execute_tool


class ToolTests(unittest.TestCase):
    def test_downtime(self):
        r = execute_tool("calculate_downtime", '{"hours": 5, "cost_per_hour": 2000}')
        self.assertEqual(r["result"], {"total_cost": 10000})

    def test_repair(self):
        r = execute_tool("estimate_repair_cost", '{"parts_cost": 5000, "labor_cost": 3000}')
        self.assertEqual(r["result"], {"repair_cost": 8000})

    def test_summary(self):
        r = execute_tool("generate_summary",
                         '{"report_text": "Motor failure occurred. Bearing replaced. Lunch was good."}')
        self.assertEqual(r["status"], "success")

    def test_rejects_bad_input(self):
        for args in ('{"hours": "five", "cost_per_hour": 2000}',
                     '{"hours": "5", "cost_per_hour": 2000}',
                     '{"hours": -1, "cost_per_hour": 2000}',
                     '{"hours": 5}', '{"hours": 5, "cost_per_hour": 1, "x": 1}', 'oops'):
            self.assertEqual(execute_tool("calculate_downtime", args)["status"], "error", args)

    def test_unknown_tool(self):
        self.assertEqual(execute_tool("delete_files", "{}")["status"], "error")


if __name__ == "__main__":
    unittest.main()

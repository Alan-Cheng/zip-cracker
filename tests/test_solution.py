from __future__ import annotations

import json
import unittest
from pathlib import Path

from solution import Solver


def _load_case(case_path: Path) -> dict:
    return json.loads(case_path.read_text(encoding="utf-8"))


class TestSolver(unittest.TestCase):
    def setUp(self) -> None:
        self.solver = Solver()
        self.case_paths = sorted(Path("test_case").glob("*.json"))
        if not self.case_paths:
            self.fail("找不到 test_case/*.json 測試資料")

    def test_all_cases(self) -> None:
        for case_path in self.case_paths:
            with self.subTest(case=case_path.name):
                case_data = _load_case(case_path)
                matrix = case_data["matrix"]
                expected = case_data["expected_step_matrix"]
                result = self.solver.solve(matrix)
                self.assertEqual(
                    result,
                    expected,
                    f"{case_path.name} 驗證失敗：回傳路徑矩陣不符合預期",
                )


if __name__ == "__main__":
    unittest.main()

# Progress Log

## 2026-05-27
- 建立規劃檔：`task_plan.md`、`findings.md`、`progress.md`。
- 下一步：確認專案結構，開始實作 `test_case` 產生器與可視化輸出。
- 已新增 `generate_test_cases.py`，定義 5 組案例設定（不同矩陣尺寸與固定編號數）。
- 已執行 `poetry run python generate_test_cases.py`。
- 已成功產生：
  - `test_case/case_01_small.{json,txt}`
  - `test_case/case_02_rect.{json,txt}`
  - `test_case/case_03_medium.{json,txt}`
  - `test_case/case_04_wide.{json,txt}`
  - `test_case/case_05_large.{json,txt}`
- 依新需求調整：
  - JSON 的 `matrix` 改為「每列一行」矩形顯示。
  - 案例改為保證有解，並於 JSON 提供 `solution_path`。

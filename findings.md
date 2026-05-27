# Findings

## 2026-05-27
- 專案已使用 Poetry，且設定為 dependency-only（`package-mode = false`）。
- 目前幾乎沒有專案 Python 原始碼；需要直接建立產生測試案例的腳本與輸出資料夾。
- `test_case` 資料夾原本存在但為空。
- 以固定 seed 產生案例可確保每次輸出一致，便於測試與回歸比較。
- 目前輸出格式為：
  - `.json`：機器可讀（含矩陣、規則、尺寸、seed）
  - `.txt`：人類可讀（可視化矩陣）

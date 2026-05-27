from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CaseConfig:
    name: str
    rows: int
    cols: int
    fixed_count: int
    seed: int


CASE_CONFIGS = [
    CaseConfig(name="case_01_small", rows=4, cols=4, fixed_count=4, seed=11),
    CaseConfig(name="case_02_rect", rows=5, cols=7, fixed_count=6, seed=22),
    CaseConfig(name="case_03_medium", rows=6, cols=6, fixed_count=8, seed=33),
    CaseConfig(name="case_04_wide", rows=4, cols=9, fixed_count=7, seed=44),
    CaseConfig(name="case_05_large", rows=8, cols=8, fixed_count=12, seed=55),
]


def generate_matrix(rows: int, cols: int, fixed_count: int, seed: int) -> list[list[int]]:
    if fixed_count < 1:
        raise ValueError("fixed_count 必須 >= 1")
    if fixed_count > rows * cols:
        raise ValueError("fixed_count 不能大於矩陣格數")

    path = build_snake_path(rows, cols)
    fixed_steps = choose_fixed_steps(len(path), fixed_count, seed)

    matrix = [[0 for _ in range(cols)] for _ in range(rows)]
    for number, step in enumerate(fixed_steps, start=1):
        r, c = path[step]
        matrix[r][c] = number
    return matrix


def build_snake_path(rows: int, cols: int) -> list[tuple[int, int]]:
    path: list[tuple[int, int]] = []
    for r in range(rows):
        if r % 2 == 0:
            col_range = range(cols)
        else:
            col_range = range(cols - 1, -1, -1)
        for c in col_range:
            path.append((r, c))
    return path


def choose_fixed_steps(total_cells: int, fixed_count: int, seed: int) -> list[int]:
    rng = random.Random(seed)

    if fixed_count == 1:
        return [0]

    # 規則固定：
    # - 第一步是編號 1
    # - 最後一步是編號 x（最後一個編號）
    steps = {0, total_cells - 1}
    if fixed_count > 2:
        choices = list(range(1, total_cells - 1))
        steps.update(rng.sample(choices, fixed_count - 2))
    return sorted(steps)


def render_matrix(matrix: list[list[int]]) -> str:
    rows = len(matrix)
    cols = len(matrix[0]) if rows else 0
    max_value = max(max(row) for row in matrix) if rows and cols else 0
    width = max(2, len(str(max_value)))

    lines: list[str] = []
    for row in matrix:
        parts = []
        for value in row:
            if value == 0:
                parts.append("." * width)
            else:
                parts.append(str(value).rjust(width, " "))
        lines.append(" ".join(parts))
    return "\n".join(lines)


def build_step_matrix(rows: int, cols: int, path: list[tuple[int, int]]) -> list[list[int]]:
    step_matrix = [[0 for _ in range(cols)] for _ in range(rows)]
    for step, (r, c) in enumerate(path):
        step_matrix[r][c] = -step
    return step_matrix


def write_case(output_dir: Path, config: CaseConfig) -> None:
    path = build_snake_path(config.rows, config.cols)
    fixed_steps = choose_fixed_steps(len(path), config.fixed_count, config.seed)
    matrix = generate_matrix(config.rows, config.cols, config.fixed_count, config.seed)
    expected_step_matrix = build_step_matrix(config.rows, config.cols, path)
    visual = render_matrix(matrix)

    data = {
        "name": config.name,
        "rows": config.rows,
        "cols": config.cols,
        "fixed_count": config.fixed_count,
        "seed": config.seed,
        "rules": [
            "從編號 1 開始遍歷",
            "目標是遍歷填滿所有格子",
            "路徑不可跨越任何固定編號格",
            "最後一個格子必須是最後編號 x",
            "答案矩陣值必須是 0, -1, -2, ..., -(m*n)+1",
        ],
        "matrix": matrix,
        "expected_step_matrix": expected_step_matrix,
    }

    json_path = output_dir / f"{config.name}.json"
    txt_path = output_dir / f"{config.name}.txt"

    json_path.write_text(to_pretty_case_json(data), encoding="utf-8")

    txt_content = (
        f"Case: {config.name}\n"
        f"Size: {config.rows} x {config.cols}\n"
        f"Fixed numbers: 1..{config.fixed_count}\n"
        f"Seed: {config.seed}\n\n"
        "Legend: '.'=empty, number=fixed numbered cell\n\n"
        "Input matrix:\n"
        f"{visual}\n\n"
        "Expected rule for answer matrix values: 0, -1, -2, ..., -(m*n)+1\n"
        "(Each cell value means the step index with negative sign)\n"
    )
    txt_path.write_text(txt_content, encoding="utf-8")


def to_pretty_case_json(data: dict) -> str:
    lines = [
        "{",
        f'  "name": {json.dumps(data["name"], ensure_ascii=False)},',
        f'  "rows": {data["rows"]},',
        f'  "cols": {data["cols"]},',
        f'  "fixed_count": {data["fixed_count"]},',
        f'  "seed": {data["seed"]},',
        '  "rules": [',
    ]

    rules: list[str] = data["rules"]
    for idx, rule in enumerate(rules):
        suffix = "," if idx < len(rules) - 1 else ""
        lines.append(f"    {json.dumps(rule, ensure_ascii=False)}{suffix}")
    lines.append("  ],")

    lines.append('  "matrix": [')
    matrix: list[list[int]] = data["matrix"]
    for idx, row in enumerate(matrix):
        suffix = "," if idx < len(matrix) - 1 else ""
        row_text = ", ".join(str(v) for v in row)
        lines.append(f"    [{row_text}]{suffix}")
    lines.append("  ],")

    lines.append('  "expected_step_matrix": [')
    expected_step_matrix: list[list[int]] = data["expected_step_matrix"]
    for idx, row in enumerate(expected_step_matrix):
        suffix = "," if idx < len(expected_step_matrix) - 1 else ""
        row_text = ", ".join(str(v) for v in row)
        lines.append(f"    [{row_text}]{suffix}")
    lines.append("  ]")
    lines.append("}")

    return "\n".join(lines) + "\n"


def main() -> None:
    output_dir = Path("test_case")
    output_dir.mkdir(parents=True, exist_ok=True)

    for config in CASE_CONFIGS:
        write_case(output_dir, config)

    print(f"Generated {len(CASE_CONFIGS)} test cases in: {output_dir.resolve()}")


if __name__ == "__main__":
    main()

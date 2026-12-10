"""Validações pequenas e reutilizáveis para CSVs operacionais."""
from __future__ import annotations

import csv
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class QualityReport:
    rows: int
    duplicate_rows: int
    null_cells: int
    negative_metrics: int
    missing_columns: tuple[str, ...]

    @property
    def passed(self) -> bool:
        return not (self.duplicate_rows or self.null_cells or self.negative_metrics or self.missing_columns)


def validate_csv(path: str | Path, required: tuple[str, ...] = ("shipment_id", "status", "freight_cost")) -> QualityReport:
    with Path(path).open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields = tuple(reader.fieldnames or ())
        missing = tuple(column for column in required if column not in fields)
        rows = list(reader)
    signatures = [tuple(sorted(row.items())) for row in rows]
    duplicate_rows = len(signatures) - len(set(signatures))
    null_cells = sum(1 for row in rows for value in row.values() if value is None or not value.strip())
    negative_metrics = sum(1 for row in rows if _as_float(row.get("freight_cost")) < 0)
    return QualityReport(len(rows), duplicate_rows, null_cells, negative_metrics, missing)


def _as_float(value: str | None) -> float:
    try:
        return float(value or 0)
    except ValueError:
        return 0.0


def main() -> int:
    report = validate_csv(sys.argv[1])
    print(report)
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())

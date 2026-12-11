"""Rebuild the cleaned dataset and a data-quality log from the raw workbook.

Usage:  python scripts/run_pipeline.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from superstore_eda import PROCESSED_PATH, REPORT_DIR, build_orders, clean_orders, load_raw  # noqa: E402


def main() -> None:
    sheets = load_raw()
    df, log = clean_orders(build_orders(sheets))
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "cleaning_log.json").write_text(json.dumps(log, indent=2))
    print(f"Saved {PROCESSED_PATH} ({len(df):,} rows)")
    print(json.dumps(log, indent=2))


if __name__ == "__main__":
    main()

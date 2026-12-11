"""Loading, joining and cleaning the Superstore workbook."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW_PATH = ROOT / "data" / "raw" / "sample_superstore.xls"
PROCESSED_PATH = ROOT / "data" / "processed" / "orders_clean.csv"
FIG_DIR = ROOT / "reports" / "figures"
REPORT_DIR = ROOT / "reports"


def load_raw(path: Path | str = RAW_PATH) -> dict[str, pd.DataFrame]:
    """Read the three sheets (Orders, People, Returns) untouched."""
    return pd.read_excel(path, sheet_name=None)


def build_orders(sheets: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Join Orders with the regional manager and the returns flag (no cleaning yet)."""
    orders = sheets["Orders"].copy()
    people = sheets["People"].drop_duplicates("Region")
    returns = sheets["Returns"].drop_duplicates("Order ID")
    orders = orders.merge(people, on="Region", how="left")
    orders = orders.merge(returns, on="Order ID", how="left")
    orders["Returned"] = orders["Returned"].eq("Yes")
    return orders


def clean_orders(orders: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Apply documented cleaning steps and engineer features.

    Returns the cleaned frame and a log of what changed, so every step is auditable.
    """
    df = orders.copy()
    log: dict = {"rows_in": len(df)}

    # 1. exact duplicates (ignoring the surrogate Row ID)
    dup_mask = df.drop(columns="Row ID").duplicated()
    log["exact_duplicates_removed"] = int(dup_mask.sum())
    df = df.loc[~dup_mask].copy()

    # 2. postal codes are identifiers, not numbers: restore US leading zeros
    pc = df["Postal Code"].astype(str).str.strip()
    is_us = df["Country/Region"].eq("United States")
    fixed = is_us & pc.str.len().lt(5)
    log["us_postal_codes_zero_padded"] = int(fixed.sum())
    pc = pc.where(~fixed, pc.str.zfill(5))
    df["Postal Code"] = pc

    # 3. engineered features
    df["Order Year"] = df["Order Date"].dt.year
    df["Order Month"] = df["Order Date"].dt.month
    df["Order YearMonth"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    df["Ship Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
    df["Profit Margin"] = df["Profit"] / df["Sales"]
    df["Is Loss"] = df["Profit"] < 0
    df["Discounted"] = df["Discount"] > 0
    df["Discount Band"] = pd.cut(
        df["Discount"],
        bins=[-0.001, 0, 0.1, 0.2, 0.4, 1.0],
        labels=["0%", "1-10%", "11-20%", "21-40%", ">40%"],
    )

    log["rows_out"] = len(df)
    return df.reset_index(drop=True), log


def load_clean(refresh: bool = False) -> pd.DataFrame:
    """Load the cleaned orders table, rebuilding it from the raw workbook if needed."""
    if PROCESSED_PATH.exists() and not refresh:
        return pd.read_csv(
            PROCESSED_PATH,
            parse_dates=["Order Date", "Ship Date", "Order YearMonth"],
            dtype={"Postal Code": str},
        )
    df, _ = clean_orders(build_orders(load_raw()))
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)
    return df

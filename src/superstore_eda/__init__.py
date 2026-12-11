"""Reusable helpers for the Superstore EDA project."""
from .data import load_raw, build_orders, clean_orders, load_clean, ROOT, RAW_PATH, PROCESSED_PATH, FIG_DIR, REPORT_DIR
from .viz import set_style, save_fig
from .stats import cramers_v, kruskal_with_effect, normality_summary

__all__ = [
    "load_raw", "build_orders", "clean_orders", "load_clean",
    "ROOT", "RAW_PATH", "PROCESSED_PATH", "FIG_DIR", "REPORT_DIR",
    "set_style", "save_fig", "cramers_v", "kruskal_with_effect", "normality_summary",
]

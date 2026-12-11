"""Plot styling and figure saving."""
from __future__ import annotations

import matplotlib.pyplot as plt
import seaborn as sns

from .data import FIG_DIR


def set_style() -> None:
    sns.set_theme(style="whitegrid", context="notebook", palette="deep")
    plt.rcParams.update({"figure.dpi": 110, "axes.titleweight": "bold", "axes.titlesize": 12})


def save_fig(fig, name: str) -> None:
    """Save a figure to reports/figures/<name>.png."""
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{name}.png", dpi=150, bbox_inches="tight")

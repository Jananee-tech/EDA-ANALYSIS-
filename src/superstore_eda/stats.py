"""Small statistical helpers used in the hypothesis-testing notebook."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


def cramers_v(table: pd.DataFrame) -> float:
    """Bias-corrected Cramer's V for a contingency table."""
    chi2 = stats.chi2_contingency(table)[0]
    n = table.to_numpy().sum()
    r, k = table.shape
    phi2 = max(0, chi2 / n - (k - 1) * (r - 1) / (n - 1))
    rc, kc = r - (r - 1) ** 2 / (n - 1), k - (k - 1) ** 2 / (n - 1)
    return float(np.sqrt(phi2 / max(1e-12, min(kc - 1, rc - 1))))


def kruskal_with_effect(groups: list[np.ndarray]) -> tuple[float, float, float]:
    """Kruskal-Wallis H, p-value and epsilon-squared effect size."""
    h, p = stats.kruskal(*groups)
    n, k = sum(len(g) for g in groups), len(groups)
    eps2 = (h - k + 1) / (n - k)
    return float(h), float(p), float(max(eps2, 0))


def normality_summary(s: pd.Series, sample: int = 5000, seed: int = 42) -> dict:
    """Skewness, kurtosis and Shapiro-Wilk on a random sample."""
    x = s.dropna()
    xs = x.sample(min(sample, len(x)), random_state=seed)
    w, p = stats.shapiro(xs)
    return {"skew": x.skew(), "excess_kurtosis": x.kurt(), "shapiro_W": w, "shapiro_p": p}

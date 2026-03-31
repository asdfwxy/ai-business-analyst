from __future__ import annotations

from typing import List
import pandas as pd
import matplotlib.pyplot as plt


def plot_numeric_histograms(df: pd.DataFrame, max_cols: int = 2) -> List[plt.Figure]:
    """
    Create histogram figures for up to max_cols numeric columns.
    """
    figures = []
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()[:max_cols]

    for col in numeric_cols:
        fig, ax = plt.subplots(figsize=(6, 4))
        df[col].dropna().plot(kind="hist", bins=30, ax=ax)
        ax.set_title(f"Distribution of {col}")
        ax.set_xlabel(col)
        ax.set_ylabel("Frequency")
        figures.append(fig)

    return figures


def plot_top_categories(df: pd.DataFrame, max_cols: int = 2, top_n: int = 10) -> List[plt.Figure]:
    """
    Create bar charts for up to max_cols categorical columns.
    """
    figures = []
    categorical_cols = df.select_dtypes(exclude=["number"]).columns.tolist()[:max_cols]

    for col in categorical_cols:
        counts = df[col].astype(str).value_counts().head(top_n)

        fig, ax = plt.subplots(figsize=(8, 4))
        counts.plot(kind="bar", ax=ax)
        ax.set_title(f"Top {top_n} Categories in {col}")
        ax.set_xlabel(col)
        ax.set_ylabel("Count")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        figures.append(fig)

    return figures
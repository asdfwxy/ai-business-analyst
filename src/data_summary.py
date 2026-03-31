from __future__ import annotations

from typing import Dict, Any
import pandas as pd


def summarize_dataframe(df: pd.DataFrame) -> Dict[str, Any]:
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    categorical_cols = df.select_dtypes(exclude=["number"]).columns.tolist()

    missing_summary = df.isna().sum().to_dict()

    numeric_summary = {}
    for col in numeric_cols[:8]:
        series = df[col].dropna()
        numeric_summary[col] = {
            "mean": float(series.mean()) if not series.empty else None,
            "median": float(series.median()) if not series.empty else None,
            "min": float(series.min()) if not series.empty else None,
            "max": float(series.max()) if not series.empty else None,
        }

    categorical_summary = {}
    for col in categorical_cols[:5]:
        categorical_summary[col] = df[col].astype(str).value_counts().head(10).to_dict()

    insights = []

    insights.append(f"The dataset contains {df.shape[0]} rows and {df.shape[1]} columns.")

    if numeric_cols:
        insights.append(
            f"There are {len(numeric_cols)} numeric columns suitable for quantitative analysis."
        )

    if categorical_cols:
        insights.append(
            f"There are {len(categorical_cols)} categorical columns suitable for segmentation analysis."
        )

    missing_total = int(df.isna().sum().sum())
    if missing_total > 0:
        insights.append(
            f"The dataset contains {missing_total} missing values, which may affect downstream interpretation."
        )

    return {
        "row_count": int(df.shape[0]),
        "column_count": int(df.shape[1]),
        "numeric_columns": numeric_cols,
        "categorical_columns": categorical_cols,
        "missing_summary": missing_summary,
        "numeric_summary": numeric_summary,
        "categorical_summary": categorical_summary,
        "insights": insights,
    }
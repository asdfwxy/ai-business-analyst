from __future__ import annotations

from typing import Dict, Any


def format_data_summary(summary: Dict[str, Any]) -> str:
    """
    Convert structured dataframe summary into readable text for prompting.
    """
    lines = []

    lines.append(f"Row count: {summary.get('row_count', 'N/A')}")
    lines.append(f"Column count: {summary.get('column_count', 'N/A')}")

    numeric_columns = summary.get("numeric_columns", [])
    categorical_columns = summary.get("categorical_columns", [])

    lines.append(f"Numeric columns: {', '.join(numeric_columns) if numeric_columns else 'None'}")
    lines.append(
        f"Categorical columns: {', '.join(categorical_columns) if categorical_columns else 'None'}"
    )

    insights = summary.get("insights", [])
    if insights:
        lines.append("\nInitial insights:")
        for item in insights:
            lines.append(f"- {item}")

    numeric_summary = summary.get("numeric_summary", {})
    if numeric_summary:
        lines.append("\nNumeric summary:")
        for col, stats in numeric_summary.items():
            lines.append(
                f"- {col}: mean={stats.get('mean')}, median={stats.get('median')}, "
                f"min={stats.get('min')}, max={stats.get('max')}"
            )

    categorical_summary = summary.get("categorical_summary", {})
    if categorical_summary:
        lines.append("\nCategorical summary:")
        for col, values in categorical_summary.items():
            lines.append(f"- {col}: {values}")

    return "\n".join(lines)


def build_analysis_prompt(
    user_question: str,
    data_summary: Dict[str, Any],
    retrieved_context: str,
) -> str:
    """
    Build the final prompt for the report generator.
    """
    formatted_summary = format_data_summary(data_summary)

    prompt = f"""
You are a professional business analyst and AI analytics assistant.

Your task is to generate a structured business analysis report based on:
1. The dataset summary
2. The user's analysis question
3. Retrieved business knowledge from the knowledge base

Please follow these rules:
- Be professional, concise, and business-oriented
- Do not invent facts not supported by the provided data
- Use the retrieved knowledge to improve interpretation quality
- Clearly distinguish observed findings from suggested actions
- Focus on actionable business insights

[User Question]
{user_question}

[Dataset Summary]
{formatted_summary}

[Knowledge Base Context]
{retrieved_context}

Please generate a report with the following sections:
1. Data Overview
2. Key Findings
3. Potential Business Issues
4. Recommendations
5. Suggested Next-Step Analyses
"""
    return prompt.strip()
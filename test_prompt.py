from src.prompt_builder import build_analysis_prompt

sample_summary = {
    "row_count": 5000,
    "column_count": 8,
    "numeric_columns": ["Quantity", "UnitPrice"],
    "categorical_columns": ["Country", "Description"],
    "insights": [
        "The dataset contains transaction-level e-commerce records.",
        "There are both numeric and categorical fields suitable for revenue and segmentation analysis."
    ],
    "numeric_summary": {
        "Quantity": {"mean": 12.4, "median": 6.0, "min": 1.0, "max": 200.0},
        "UnitPrice": {"mean": 3.8, "median": 2.5, "min": 0.5, "max": 99.0},
    },
    "categorical_summary": {
        "Country": {"United Kingdom": 4200, "France": 300, "Germany": 200},
        "Description": {"WHITE HANGING HEART T-LIGHT HOLDER": 150}
    },
}

sample_context = """
[Source: business_metrics.md | Chunk: 0]
GMV is the total value of all transactions.
AOV = Total Revenue / Number of Orders.

[Source: funnel_analysis.md | Chunk: 0]
Funnel analysis identifies user drop-off across steps such as browsing, add-to-cart, and purchase.
"""

prompt = build_analysis_prompt(
    user_question="Please analyze this e-commerce dataset and identify possible business opportunities.",
    data_summary=sample_summary,
    retrieved_context=sample_context,
)

print(prompt)
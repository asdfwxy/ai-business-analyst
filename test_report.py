from src.report_generator import generate_report

sample_prompt = """
You are a professional business analyst.

Please analyze the following summary and generate a concise business report.

Dataset summary:
- Row count: 5000
- Numeric columns: Quantity, UnitPrice
- Categorical columns: Country, Description
- Top country: United Kingdom
- Quantity mean: 12.4
- UnitPrice mean: 3.8

Knowledge:
- GMV is the total value of all transactions.
- AOV = Total Revenue / Number of Orders.
- Funnel analysis can identify drop-off points.

Output sections:
1. Data Overview
2. Key Findings
3. Potential Business Issues
4. Recommendations
5. Suggested Next-Step Analyses
"""

report = generate_report(sample_prompt)
print(report)
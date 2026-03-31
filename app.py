from __future__ import annotations

from pathlib import Path
from datetime import datetime

import pandas as pd
import streamlit as st

from src.data_summary import summarize_dataframe
from src.rag import KnowledgeBaseRAG
from src.prompt_builder import build_analysis_prompt
from src.report_generator import generate_report
from src.charts import plot_numeric_histograms, plot_top_categories


st.set_page_config(page_title="AI Business Analyst (RAG)", layout="wide")

st.title("AI Business Analyst (RAG)")
st.write(
    "Upload a CSV file, analyze the dataset automatically, retrieve business knowledge, "
    "and generate a structured business analysis report."
)

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])


@st.cache_resource
def get_rag() -> KnowledgeBaseRAG:
    rag = KnowledgeBaseRAG(knowledge_base_dir="knowledge_base")
    rag.build_index()
    return rag


def save_report(report_text: str) -> Path:
    output_dir = Path("outputs")
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = output_dir / f"report_{timestamp}.md"
    output_path.write_text(report_text, encoding="utf-8")
    return output_path


if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Failed to read CSV: {e}")
        st.stop()

    st.subheader("Dataset Preview")
    st.dataframe(df.head(20))

    if len(df) > 5000:
        st.info("Large dataset detected. Using the first 5000 rows for faster analysis.")
        df = df.head(5000)

    summary = summarize_dataframe(df)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Basic Summary")
        st.write(f"Rows: {summary['row_count']}")
        st.write(f"Columns: {summary['column_count']}")
        st.write("Numeric columns:", summary["numeric_columns"])
        st.write("Categorical columns:", summary["categorical_columns"])

    with col2:
        st.subheader("Initial Insights")
        for item in summary["insights"]:
            st.write(f"- {item}")

    st.subheader("Charts")

    numeric_figs = plot_numeric_histograms(df, max_cols=2)
    category_figs = plot_top_categories(df, max_cols=2, top_n=10)

    for fig in numeric_figs:
        st.pyplot(fig)

    for fig in category_figs:
        st.pyplot(fig)

    st.subheader("Analysis Question")
    user_question = st.text_area(
        "What would you like the AI to analyze?",
        value="Please analyze this e-commerce dataset and identify key business opportunities, issues, and recommendations.",
        height=120,
    )

    if st.button("Generate Business Report"):
        with st.spinner("Retrieving knowledge and generating report..."):
            try:
                rag = get_rag()
                retrieved_context = rag.retrieve_context(user_question, top_k=3)

                prompt = build_analysis_prompt(
                    user_question=user_question,
                    data_summary=summary,
                    retrieved_context=retrieved_context,
                )

                report = generate_report(prompt)

                output_path = save_report(report)

                st.subheader("Generated Report")
                st.markdown(report)

                st.success(f"Report saved to: {output_path}")

                with st.expander("Retrieved Knowledge Context"):
                    st.text(retrieved_context)

                with st.expander("Full Prompt"):
                    st.text(prompt)

            except Exception as e:
                st.error(f"Failed to generate report: {e}")
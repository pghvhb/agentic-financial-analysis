import re
import subprocess
import sys
import traceback
from pathlib import Path

import streamlit as st
from langchain_core.messages import HumanMessage, ToolMessage

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from autonomous_agent import app
from agent_report import generate_report


st.set_page_config(
    page_title="Financial Intelligence Agent",
    page_icon="📊",
    layout="wide"
)


def render_answer(text):
    """Normalize LaTeX delimiters for Streamlit."""
    text = re.sub(
        r"\\\[(.*?)\\\]",
        lambda m: "\n\n$$\n" + m.group(1).strip() + "\n$$\n\n",
        text,
        flags=re.DOTALL
    )

    text = re.sub(
        r"\\\((.*?)\\\)",
        lambda m: "$" + m.group(1).strip() + "$",
        text,
        flags=re.DOTALL
    )

    st.markdown(text)


def show_error(error, message):
    """Log failures locally and show a concise message in the dashboard."""
    traceback.print_exc()
    cause = error
    while cause is not None:
        if getattr(cause, "status_code", None) == 429:
            st.warning("The LLM provider's API rate limit has been reached. Please try again after the quota resets.")
            return
        cause = cause.__cause__
    st.error(message)


st.title("Financial Intelligence Agent")
st.caption(
    "Autonomous Financial Analysis | Hybrid Retrieval | LangGraph"
)

with st.sidebar:
    st.header("System Overview")

    st.markdown("""
    **Knowledge Base**

    RBC 2025 Annual Report

    **Core Technologies**

    - LangGraph
    - GPT-OSS-20B
    - Sentence Transformers
    - BM25 & RRF
    - Pydantic
    - Pytest
    """)

    st.divider()

    st.markdown("""
    **Document Index**

    - 246 PDF pages
    - 1,795 document chunks
    - 384-dimensional embeddings
    """)

    st.divider()

    st.caption(
        "Independent AI engineering portfolio project. "
        "Not affiliated with Royal Bank of Canada."
    )


qa_tab, report_tab, test_tab = st.tabs([
    "Financial Q&A",
    "Structured Financial Report",
    "Testing & Evaluation"
])


# ------------------------------------------------
# Financial Q&A
# ------------------------------------------------

with qa_tab:
    st.subheader("Financial Analysis")

    question = st.text_area(
        "Ask a financial question",
        value="Calculate RBC's net profit margin in 2025.",
        height=90
    )

    if st.button("Analyze Question", type="primary"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            try:
                with st.spinner("Analyzing financial information..."):
                    st.session_state["qa_result"] = app.invoke(
                        {"messages": [
                            HumanMessage(content=question)
                        ]},
                        config={"recursion_limit": 15}
                    )
            except Exception as error:
                st.session_state.pop("qa_result", None)
                show_error(error, "Analysis failed. Check the local terminal.")

    if "qa_result" in st.session_state:
        messages = st.session_state["qa_result"]["messages"]

        tool_messages = [
            message for message in messages
            if isinstance(message, ToolMessage)
        ]

        st.divider()

        with st.container(border=True):
            st.subheader("Analysis Result")
            render_answer(messages[-1].content)

        st.subheader("Agent Activity")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Tool Executions",
            len(tool_messages),
            border=True
        )

        col2.metric(
            "Retrieval Calls",
            sum(
                m.name == "search_financial_report"
                for m in tool_messages
            ),
            border=True
        )

        col3.metric(
            "Calculation Calls",
            sum(
                m.name == "profit_margin"
                for m in tool_messages
            ),
            border=True
        )

        with st.expander("View Agent Execution History"):

            tool_labels = {
                "search_financial_report": "Document Retrieval",
                "profit_margin": "Financial Calculation"
            }

            for index, message in enumerate(tool_messages, 1):
                label = tool_labels.get(
                    message.name,
                    message.name
                )

                st.markdown(f"**Step {index} — {label}**")
                render_answer(str(message.content))
                st.divider()

        with st.expander("View Tool Arguments"):
            for message in messages:
                for call in getattr(message, "tool_calls", []):
                    st.markdown(f"**{call['name']}**")
                    st.json(call["args"])


# ------------------------------------------------
# Structured Financial Report
# ------------------------------------------------

with report_tab:
    st.subheader("Annual Financial Performance")
    st.caption("Consolidated financial results · Fiscal year 2025")

    if st.button("Generate Financial Report", type="primary"):
        try:
            with st.spinner("Generating structured financial report..."):
                st.session_state["financial_report"] = generate_report(
                    "Generate a financial report for RBC in 2025, "
                    "including total revenue, net income, "
                    "net profit margin, reported currency, financial units "
                    "and source page numbers."
                )

        except Exception as error:
            st.session_state.pop("financial_report", None)
            show_error(error, "Report generation failed. Check the local terminal.")

    if "financial_report" in st.session_state:
        report = st.session_state["financial_report"]

        st.divider()
        st.markdown(f"### {report.company}")
        st.caption(f"Fiscal Year: {report.fiscal_year}")

        def format_amount(value):
            if value is None:
                return "Unavailable"

            if report.unit == "million":
                return f"{report.currency or ''} {value / 1000:,.2f}B".strip()

            return (
                f"{report.currency or ''} "
                f"{value:,.2f} {report.unit or ''}"
            ).strip()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Revenue",
            format_amount(report.revenue),
            border=True
        )

        col2.metric(
            "Net Income",
            format_amount(report.net_income),
            border=True
        )

        col3.metric(
            "Net Profit Margin",
            f"{report.net_profit_margin:.2f}%"
            if report.net_profit_margin is not None
            else "Unavailable",
            border=True
        )

        st.divider()

        with st.container(border=True):
            st.subheader("Source References")

            for page in sorted(set(report.source_pages)):
                st.markdown(f"- Annual Report — PDF page {page}")

            st.caption(
                "References are generated by the agent "
                "and require independent verification."
            )

        if report.limitations:
            for limitation in report.limitations:
                st.warning(limitation)

        with st.expander("View Structured JSON"):
            st.json(report.model_dump())

        st.download_button(
            "Download JSON Report",
            data=report.model_dump_json(indent=2),
            file_name="rbc_2025_financial_report.json",
            mime="application/json"
        )


# ------------------------------------------------
# Testing & Evaluation
# ------------------------------------------------

with test_tab:
    st.subheader("System Reliability & Evaluation")

    st.caption(
        "Historical development results — December 2026"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Unit Tests",
        "6 / 6",
        border=True
    )

    col2.metric(
        "Answer Accuracy",
        "83.3%",
        border=True
    )

    col3.metric(
        "Full Behavioural Success",
        "50%",
        border=True
    )

    st.caption(
        "Results are based on six unit tests and six manual "
        "end-to-end questions, not a large-scale benchmark."
    )

    st.divider()
    st.subheader("Automated Unit Tests")

    st.markdown("""
    Test coverage includes:

    - Normal profit margin calculation
    - Negative net income
    - Division-by-zero handling
    - Missing arguments
    - Invalid argument types
    - Unexpected arguments
    """)

    if st.button("Run Unit Tests", type="primary"):
        try:
            with st.spinner("Running pytest..."):
                result = subprocess.run(
                    [
                        sys.executable,
                        "-m",
                        "pytest",
                        "tests/test_financial_tools.py",
                        "-v",
                        "--color=no"
                    ],
                    capture_output=True,
                    text=True,
                    cwd=ROOT,
                    timeout=60
                )

                st.session_state["test_result"] = {
                    "returncode": result.returncode,
                    "output": result.stdout + result.stderr
                }

        except Exception:
            st.session_state.pop("test_result", None)
            st.error("Unable to complete the test run.")

    if "test_result" in st.session_state:
        result = st.session_state["test_result"]

        if result["returncode"] == 0:
            st.success("All selected unit tests passed.")
        else:
            st.error("The test run did not complete successfully.")

        with st.expander("Live Pytest Results", expanded=True):
            st.code(result["output"], language="text")

    st.divider()
    st.subheader("End-to-End Evaluation")

    st.success("Historical financial retrieval — Passed")
    st.warning("Business segment retrieval — Citation failure")
    st.error("Multi-tool historical calculation — Failed")
    st.success("Negative profit margin — Passed")
    st.success("Missing calculation input — Passed")
    st.warning("General financial knowledge — Inefficient tool use")

    with st.expander("Evaluation Findings & Limitations"):
        st.markdown("""
        - Retrieval errors can propagate through calculations.
        - Schema validation does not establish factual accuracy.
        - Autonomous tool selection can be inconsistent.
        - Source citations require independent verification.
        - Financial table extraction remains challenging.
        - Evaluation coverage is limited to a small test set.
        """)


st.divider()

st.caption(
    "Designed and developed by Pegah Vaheb · 2026"
)

st.caption(
    "Experimental AI system | Financial information and "
    "citations should be independently verified."
)

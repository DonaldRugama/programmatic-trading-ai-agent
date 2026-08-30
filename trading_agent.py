"""Programmatic Trading Report AI Agent.

A portfolio-friendly example of an AI agent that uses Google Vertex AI,
Gemini, and custom Python tools to inspect and analyze CSV/Excel reports.
"""

import argparse
import os
from pathlib import Path
from typing import Any

import pandas as pd
import vertexai
from vertexai import agent_engines


MODEL_NAME = os.getenv("VERTEX_MODEL", "gemini-2.5-flash")
GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
GOOGLE_CLOUD_LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")


# ============================================================
# STEP 1: LOAD REPORTS
# ============================================================

def load_report(filename: str) -> pd.DataFrame:
    """Load a CSV or Excel report into a pandas DataFrame."""
    path = Path(filename)

    if not path.exists():
        raise FileNotFoundError(f"Report not found: {path}")

    suffix = path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(path)
    elif suffix in {".xlsx", ".xls"}:
        df = pd.read_excel(path)
    else:
        raise ValueError("Unsupported file type. Please use CSV, XLSX, or XLS.")

    if df.empty:
        raise ValueError("The report is empty.")

    # Remove rows where the first column is empty.
    return df.dropna(subset=[df.columns[0]])


# ============================================================
# STEP 2: AGENT TOOLS
# ============================================================

def inspect_report(filename: str) -> dict[str, Any]:
    """Return available columns and two sample rows from a report."""
    df = load_report(filename)

    return {
        "columns": df.columns.tolist(),
        "sample_rows": df.head(2).to_dict(orient="records"),
    }


def run_flexible_analysis(
    filename: str,
    group_by: str,
    metrics: list[str],
) -> list[dict[str, Any]]:
    """Group a report by one column and sum selected numeric metrics."""
    df = load_report(filename)

    if group_by not in df.columns:
        raise ValueError(
            f"Unknown group_by column: {group_by}. "
            f"Available columns: {df.columns.tolist()}"
        )

    missing_metrics = [metric for metric in metrics if metric not in df.columns]
    if missing_metrics:
        raise ValueError(
            f"Unknown metric column(s): {missing_metrics}. "
            f"Available columns: {df.columns.tolist()}"
        )

    for col in metrics:
        # Examples: "$1,250.00" -> 1250.00 and "45%" -> 45.
        df[col] = pd.to_numeric(
            df[col]
            .astype(str)
            .str.replace(r"[%,$]", "", regex=True),
            errors="coerce",
        )

    summary = df.groupby(group_by, dropna=False)[metrics].sum().reset_index()
    return summary.to_dict(orient="records")


# ============================================================
# STEP 3: AGENT INSTRUCTIONS
# ============================================================

INSTRUCTIONS = """
You are a Senior Programmatic Trader analyzing advertising performance reports.

When a user asks about a report:

1. ALWAYS begin by using the `inspect_report` tool.
2. Tell the user which columns are available in the report.
3. Suggest 2-3 useful analyses based only on the columns that actually exist.
4. When the user requests an analysis, use `run_flexible_analysis` to calculate it.
5. Clearly separate calculated results from recommendations.
6. Do not invent metrics or values that are not present in the report.
7. Present findings in clear business language and provide practical optimization ideas.
"""


# ============================================================
# STEP 4: CREATE THE AGENT
# ============================================================

def create_agent() -> agent_engines.LangchainAgent:
    """Initialize Vertex AI and return the trading report agent."""
    if not GOOGLE_CLOUD_PROJECT:
        raise EnvironmentError(
            "GOOGLE_CLOUD_PROJECT is not set. Add it as an environment variable "
            "before running the agent."
        )

    vertexai.init(
        project=GOOGLE_CLOUD_PROJECT,
        location=GOOGLE_CLOUD_LOCATION,
    )

    return agent_engines.LangchainAgent(
        model=MODEL_NAME,
        system_instruction=INSTRUCTIONS,
        tools=[inspect_report, run_flexible_analysis],
    )


# ============================================================
# STEP 5: INTERACTIVE CHAT
# ============================================================

def run_chat(filename: str) -> None:
    """Start an interactive terminal chat for a selected report."""
    report_path = str(Path(filename).expanduser().resolve())
    load_report(report_path)  # Validate the file before starting the agent.
    agent = create_agent()

    print("Agent is ready.")
    print(f"Report: {report_path}")
    print("Ask questions about your report.")
    print("Type 'exit' to quit.\n")

    while True:
        user_question = input("You: ").strip()

        if user_question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        if not user_question:
            continue

        query = (
            f"The report is located at {report_path}. "
            f"User question: {user_question}"
        )

        response = agent.query(input=query)
        output = response.get("output", response)

        print("\nAgent:")

        if isinstance(output, list):
            clean_text = "".join(
                item.get("text", "") if isinstance(item, dict) else str(item)
                for item in output
            )
            print(clean_text)
        else:
            print(output)

        print()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze a CSV or Excel trading report with an AI agent."
    )
    parser.add_argument(
        "report",
        help="Path to a CSV, XLSX, or XLS report.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    run_chat(args.report)

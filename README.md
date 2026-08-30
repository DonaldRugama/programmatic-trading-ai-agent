# Programmatic Trading AI Agent

A portfolio project that demonstrates an AI agent built with **Python, Google Vertex AI, Gemini, LangChain, and pandas**. The agent can inspect CSV or Excel advertising reports, identify available columns, perform flexible grouped analysis, and generate business-oriented optimization recommendations.

## What this project demonstrates

- AI agent design
- LLM integration with Gemini on Vertex AI
- Tool / function calling
- System instructions and agent behavior
- CSV and Excel data analysis with pandas
- Dynamic report inspection
- Context-aware business recommendations

## How it works

```text
User question
     |
     v
Gemini / LangChain Agent
     |
     +--> inspect_report()
     |
     +--> run_flexible_analysis()
     |
     v
CSV or Excel report
     |
     v
Analysis + optimization recommendations
```

The agent is instructed to inspect the report before analyzing it. This allows it to discover the actual dimensions and metrics available instead of assuming a fixed report format.

## Project structure

```text
programmatic-trading-ai-agent/
├── trading_agent.py
├── requirements.txt
├── README.md
├── .gitignore
└── sample_data/
    └── sample_trading_report.csv
```

## Setup

### 1. Clone the repository

```bash
git clone <YOUR-REPOSITORY-URL>
cd programmatic-trading-ai-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Google Cloud

This project expects your Google Cloud project to be supplied through environment variables rather than hard-coded into the source code.

Windows PowerShell:

```powershell
$env:GOOGLE_CLOUD_PROJECT="your-project-id"
$env:GOOGLE_CLOUD_LOCATION="us-central1"
```

macOS/Linux:

```bash
export GOOGLE_CLOUD_PROJECT="your-project-id"
export GOOGLE_CLOUD_LOCATION="us-central1"
```

You must also authenticate your local environment with Google Cloud using an appropriate supported authentication method.

## Run the agent

Try the included sample report:

```bash
python trading_agent.py sample_data/sample_trading_report.csv
```

Then ask questions such as:

```text
What columns are available?
Analyze spend and revenue by campaign.
Which campaign appears strongest based on revenue?
What optimization opportunities do you see?
```

## Agent tools

### `inspect_report()`

Reads the selected report and returns its available columns plus sample rows. The agent uses this tool first so it understands the report structure.

### `run_flexible_analysis()`

Groups the report by a selected dimension and sums one or more selected numeric metrics. It also cleans common currency and percentage formatting before calculation.

## Example use case

A programmatic trader receives a campaign performance export and wants to quickly understand performance by campaign, line item, or another available report dimension. The agent inspects the report, identifies the fields, performs the requested aggregation, and explains the findings in business language.

## Security and privacy

Real client reports, credentials, API keys, and local environment files should **not** be committed to this repository. The included `.gitignore` excludes common report formats and environment files. A synthetic CSV is included only for demonstration.

## Future improvements

Possible extensions include:

- Calculated KPIs such as CTR, CPM, CPC, and ROAS
- Data visualizations
- Streamlit web interface
- Multi-file analysis
- Conversation memory
- Deployment to Vertex AI Agent Engine
- Retrieval-Augmented Generation (RAG) for combining report data with campaign documentation

## Technologies

Python · pandas · Google Vertex AI · Gemini · LangChain · AI Agents · Tool Calling

# TARC Lead Intelligence

A Python and Streamlit application for organizing company-lead data, applying qualification rules, reviewing research completeness, and exporting lead reports.

> **Implementation note:** The current analyzer uses deterministic scoring rules and template-based outreach text. The inspected code does not call a live generative-AI API. The project name and earlier descriptions should not be read as evidence of a connected LLM service.

## What it does

- Imports lead data from CSV.
- Checks the expected input columns, removes duplicate rows, and fills missing values.
- Calculates a lead score and assigns a priority/status using configurable rules.
- Calculates research-completeness, evidence, and confidence indicators from available fields.
- Produces rule-based recommendations, signal summaries, and template-based LinkedIn/email follow-up text.
- Displays dashboard metrics, charts, filters, lead tables, and lead details.
- Exports processed data as CSV, Excel, and PDF reports.

## Technology

- Python
- Streamlit
- Pandas
- Matplotlib
- OpenPyXL
- ReportLab

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Muhammad-Farhan-Rao/tarc-lead-copilot.git
   cd tarc-lead-copilot
   ```

2. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the packages imported by the current application:

   ```bash
   python -m pip install streamlit pandas matplotlib openpyxl reportlab
   ```

   The repository's `requirements.txt` is currently empty, so `pip install -r requirements.txt` alone will not install the application's dependencies.

4. Start the app:

   ```bash
   streamlit run app.py
   ```

## Input data

Upload a CSV using the app's file uploader. The cleaner checks for these column names:

- `Company Name`
- `Industry`
- `Contact Role`
- `Website`
- `LinkedIn URL`
- `Reason Relevant`
- `Recommended TARC Service`

The scoring and processing code also reads fields such as `Company Size`, `Company Website`, `Contact Name`, `Contact LinkedIn`, `Source URL`, `Recent Activity`, and product/service signal fields. Use a consistent CSV schema that supplies the fields required by the processing pipeline.

## Screenshots

### Dashboard
![Lead dashboard](screenshots/Screenshot%20dashboard.png)

### Top leads
![Top leads](screenshots/Screenshot%20top_leads.png)

### Lead details
![Lead details](screenshots/Screenshot%20lead_details.png)

### Executive summary
![Executive summary](screenshots/Screenshot%20executive_summary.png)

### Opportunity insights
![Opportunity insights](screenshots/Screenshot%20opportunity_insights.png)

### Export reports
![Export reports](screenshots/Screenshot%20export.png)

## Project structure

```text
app.py
data/
reports/
screenshots/
src/
  dashboard/
  export/
  lead_intelligence/
  research/
  scoring/
  config.py
  data_cleaner.py
  lead_scorer.py
  processor.py
  ai_analyzer.py
tests/
```

## Current limitations and next steps

- Populate and maintain a reproducible dependency file.
- Expand automated tests across CSV validation, scoring, confidence, report generation, and edge cases.
- Clarify and validate the input schema in one place.
- Add a real external AI integration only if it is implemented, configured, and tested.
- Complete the unfinished or placeholder dashboard utility modules before describing them as production-ready.

## Author

**Muhammad Farhan**  
Software Engineering Student · Python · Data Processing · AI/ML

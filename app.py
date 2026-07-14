from src.lead_intelligence.opportunity_insights import generate_opportunity_insights
from src.lead_intelligence.executive_summary import generate_executive_summary
from datetime import datetime
from src.dashboard.sidebar import show_sidebar
from src.export.pdf_export import export_pdf
from src.export.excel_export import export_excel
from src.dashboard.tables import (
    show_top_leads,
    show_ready_leads,
    show_weak_leads
)
from src.scoring.engine import explain_score
from src.dashboard.charts import show_charts
from src.dashboard.metrics import show_metrics
from src.processor import process_leads
import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

if "processed_df" not in st.session_state:
    st.session_state.processed_df = None

from src.data_cleaner import clean_data

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="TARC Lead Qualification Copilot",
    page_icon="🚀",
    layout="wide"
)

show_sidebar()

st.title("🚀 TARC Lead Qualification Copilot")

st.write(
    "Upload a CSV file containing company leads. "
    "The application will clean the data, score each lead, "
    "perform AI analysis, and display the results."
)

# -----------------------------
# Upload CSV
# -----------------------------
uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

# -----------------------------
# Analyze Button
# -----------------------------
if uploaded_file is not None:

    if st.button("Analyze Leads"):
        if st.session_state.processed_df is not None:
            df = st.session_state.processed_df

            # Dashboard
            # Charts
            # Search
            # Filters
            # Lead Details
            # Download button


        # st.write("Button clicked!")

        # Save uploaded file temporarily
        with open("data/uploaded.csv", "wb") as file:
            file.write(uploaded_file.getbuffer())

        # Clean data
        with st.spinner("Analyzing leads... Please wait."):

                # Clean data
            df = clean_data("data/uploaded.csv")

            if df is not None:
                    # Score leads
                df = process_leads(df)
                st.session_state.processed_df = df


            st.success("✅ Analysis Completed Successfully!")

if st.session_state.processed_df is not None:
    df = st.session_state.processed_df

 # EVERYTHING FROM HERE...

    show_metrics(df)

    st.info(
        f"""
    📌 Dashboard Summary

    • Total Leads: {len(df)}

    • Ready for Outreach:
    {len(df[df['Lead Status'] == '🟢 Ready for Outreach'])}

    • Average Score:
    {round(df['Lead Score'].mean(), 1)}
    """
    )

    show_charts(df)

    show_top_leads(df)

    show_ready_leads(df)

    show_weak_leads(df)

    priority_filter = st.selectbox(

        "Filter by Priority",

        [
            "All",
            "High Priority",
            "Good Lead",
            "Needs More Research",
            "Low Priority"
        ]
    )
    research_filter = st.selectbox(
        "Research Completion",
        [
            "All",
            "100%",
            "75%",
            "50%",
            "25%"
        ]
    )


    # -----------------------------
    # Search
    # -----------------------------
    search = st.text_input(
        "🔍 Search Company Name"
    )

    filtered_df = df
    if research_filter != "All":
        percentage = int(research_filter.replace("%", ""))

        filtered_df = filtered_df[
            filtered_df["Research Complete %"] == percentage
            ]

    if priority_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Lead Priority"] == priority_filter
            ]

    if search:
        filtered_df = filtered_df[
            filtered_df["Company Name"]
            .str.contains(search, case=False, na=False)
        ]

    display_columns = [
        "Company Name",
        "Lead Score",
        "Lead Priority",
        "Recommended Service"
    ]

    if filtered_df.empty:
        st.warning("⚠ No matching leads found.")
        st.info("Try changing the search text or selecting a different priority filter.")
        st.stop()

    st.success(f"Showing {len(filtered_df)} lead(s)")

    st.dataframe(filtered_df[display_columns])

    st.subheader("📋 Lead Details")

    selected_company = st.selectbox(
        "Select a company",
        filtered_df["Company Name"]
    )

    selected_lead = filtered_df[
        filtered_df["Company Name"] == selected_company
        ].iloc[0]
    st.markdown("### 📊 Score Breakdown")

    score = explain_score(selected_lead)

    import pandas as pd

    score_df = pd.DataFrame(
        score.items(),
        columns=["Factor", "Score"]
    )

    st.table(score_df)

    st.markdown("### ✅ Verification")

    status = selected_lead["Verification Status"]

    if status == "🟢 Verified":
        st.success(status)

    elif status == "🟡 Pending":
        st.warning(status)

    else:
        st.error(status)

    st.write(
        "**Confidence Score:**",
        f"{selected_lead['Confidence Score']}%"
    )

    st.write(
        "**Evidence:**",
        selected_lead["Evidence Count"]
    )

    st.write(
        "**Research Complete:**",
        f"{selected_lead['Research Complete %']}%"
    )

    st.markdown("## 📊 Executive Lead Summary")

    summary = generate_executive_summary(selected_lead)

    if selected_lead["Lead Score"] >= 90:
        st.success("🟢 Premium Business Opportunity")

    elif selected_lead["Lead Score"] >= 75:
        st.warning("🟡 Good Business Opportunity")

    else:
        st.error("🔴 Limited Business Opportunity")

    st.code(summary, language=None)

    st.markdown("## 🎯 Opportunity Insights")

    insights, next_action = generate_opportunity_insights(selected_lead)

    for item in insights:
        st.write(item)

    st.info(next_action)

    st.markdown("### 🤖 AI Recommendation")

    st.write(
        "**Recommended Service:**",
        selected_lead["Recommended Service"]
    )

    st.write(
        "**Lead Status:**",
        selected_lead["Lead Status"]
    )

    evidence = selected_lead["Evidence"]
    st.progress(evidence / 5)

    st.write(f"{evidence} / 5 pieces of evidence found")
    st.write("### 📂 Research Evidence")

    st.progress(evidence / 5)

    st.write(f"{evidence} / 5 pieces of evidence found")

    st.write(
        "**Reason:**",
        selected_lead["Reason"]
    )

    st.write(
        "**Contact Name:**",
        selected_lead["Contact Name"]
    )

    st.write(
        "**Contact Role:**",
        selected_lead["Contact Role"]
    )

    st.write(
        "**Current Product/Game:**",
        selected_lead["Current Product/Game"]
    )

    st.write(
        "**Recent Activity:**",
        selected_lead["Recent Activity"]
    )

    st.write(
        "**Playable Ads Signal:**",
        selected_lead["Playable Ads Signal"]
    )

    st.write(
        "**WebGL/HTML5 Signal:**",
        selected_lead["WebGL/HTML5 Signal"]
    )

    st.markdown(
        f"[Open Source]({selected_lead['Source URL']})"
    )

    st.write(
        "**Notes:**",
        selected_lead["Notes"]
    )

    st.write(
        "**Verified Signals:**",
        selected_lead["Verified Signals"]
    )

    st.write(
        "**Inferred Signals:**",
        selected_lead["Inferred Signals"]
    )

    st.write(
        "**Missing Information:**",
        selected_lead["Missing Information"]
    )

    st.markdown("### 💼 Outreach Content")

    st.text_area(
        "LinkedIn Message",
        selected_lead["LinkedIn Message"],
        height=120
    )

    st.text_area(
        "Follow-up Message",
        selected_lead["Follow-up Message"],
        height=120
    )

    st.write(
        "**Subject:**",
        selected_lead["Cold Email Subject"]
    )

    st.text_area(
        "Cold Email",
        selected_lead["Cold Email"],
        height=180
    )

    st.markdown("---")
    st.subheader("📖 Scoring Methodology")

    st.info("""
    ### How Lead Scores Are Calculated

    The lead score is calculated using business relevance and research quality.

    **Scoring Factors**

    • Industry Match
    • Playable Ads Potential
    • HTML5 / WebGL Relevance
    • Company Size
    • AI Service Match
    • Research Completeness
    • Verified Business Signals

    The confidence score is calculated separately based on verified research evidence:

    • Company Website
    • Contact Name
    • Contact LinkedIn
    • Recent Activity
    • Source URL

    Higher confidence means the lead has stronger supporting evidence and is more suitable for outreach.
    """)

    st.caption(
        "Lead Score measures business potential. "
        "Confidence Score measures research quality."
    )

    # Save processed data
    output_file = "data/sample-output.csv"
    df.to_csv(output_file, index=False)

    excel_file = "reports/leads.xlsx"
    export_excel(df, excel_file)

    pdf_file = "reports/report.pdf"
    export_pdf(df, pdf_file)

    # Download button
    st.markdown("---")
    st.subheader("📥 Export Reports")

    col1, col2, col3 = st.columns(3)

    with col1:
        with open(output_file, "rb") as file:
            st.download_button(
                "📄 CSV",
                file,
                "processed_leads.csv"
            )

    with col2:
        with open(excel_file, "rb") as file:
            st.download_button(
                "📗 Excel",
                file,
                "verified_leads.xlsx"
            )

    with col3:
        with open(pdf_file, "rb") as file:
            st.download_button(
                "📕 PDF",
                file,
                "Lead_Report.pdf"
            )
    st.markdown("---")

    st.caption(
        """
    TARC Lead Qualification Copilot

    Version 2.1

    Developed by Rao Farhan

    Powered by Python • Pandas • Streamlit
    """
    )

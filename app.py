from src.dashboard.lead_details import show_lead_details
from src.dashboard.filters import apply_filters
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

    filtered_df = apply_filters(df)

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

    show_lead_details(filtered_df)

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

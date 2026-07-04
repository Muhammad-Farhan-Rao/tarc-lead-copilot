from src.processor import process_leads
import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

from src.data_cleaner import clean_data

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="TARC Lead Qualification Copilot",
    page_icon="🚀",
    layout="wide"
)
st.sidebar.title("About")

st.sidebar.info(
    """
AI-Powered Lead Qualification Platform

Built with:

• Python
• Pandas
• Streamlit
• Matplotlib

Developer:
Rao Farhan
"""
)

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


            st.success("✅ Analysis Completed Successfully!")
            # Dashboard Metrics
            total_leads = len(df)

            high_priority = len(
                df[df["Lead Priority"] == "High Priority"]
            )

            average_score = round(
                df["Lead Score"].mean(),
                1
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("📊 Total Leads", total_leads)

            with col2:
                st.metric("🔥 High Priority", high_priority)

            with col3:
                st.metric("⭐ Average Score", average_score)

            st.subheader("📊 Lead Priority Distribution")

            priority_counts = df["Lead Priority"].value_counts()

            fig, ax = plt.subplots()

            ax.bar(
                priority_counts.index,
                priority_counts.values
            )

            ax.set_xlabel("Priority")

            ax.set_ylabel("Number of Leads")

            ax.set_title("Lead Priority Distribution")

            st.pyplot(fig)

            st.subheader("⭐ Lead Score Distribution")

            fig2, ax2 = plt.subplots()

            ax2.hist(
                df["Lead Score"],
                bins=5
            )

            ax2.set_xlabel("Lead Score")

            ax2.set_ylabel("Companies")

            ax2.set_title("Lead Score Distribution")

            st.pyplot(fig2)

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

            # -----------------------------
            # Search
            # -----------------------------
            search = st.text_input(
                "🔍 Search Company Name"
            )

            filtered_df = df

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
            st.write(df.columns)

            st.dataframe(filtered_df[display_columns])

            st.subheader("📋 Lead Details")

            selected_company = st.selectbox(
                "Select a company",
                filtered_df["Company Name"]
            )

            selected_lead = filtered_df[
                filtered_df["Company Name"] == selected_company
                ].iloc[0]

            st.markdown("### 🤖 AI Recommendation")

            st.write(
                "**Recommended Service:**",
                selected_lead["Recommended Service"]
            )

            st.write(
                "**Reason:**",
                selected_lead["Reason"]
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

            st.text_area(
                "Cold Email",
                selected_lead["Cold Email"],
                height=180
            )

            # Save processed data
            output_file = "data/sample-output.csv"
            df.to_csv(output_file, index=False)

            # Download button
            with open(output_file, "rb") as file:
                st.download_button(
                    label="📥 Download Processed CSV",
                    data=file,
                    file_name="processed_leads.csv",
                    mime="text/csv"
                )

            st.markdown("---")

            st.caption(
                "Developed by Rao Farhan | AI-Powered Lead Qualification Platform"
            )
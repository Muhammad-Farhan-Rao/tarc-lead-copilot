import streamlit as st


def apply_filters(df):
    """
    Apply search and priority filters.
    """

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

    search = st.text_input(
        "🔍 Search Company Name"
    )

    filtered_df = df

    if research_filter != "All":

        percentage = int(
            research_filter.replace("%", "")
        )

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

    return filtered_df
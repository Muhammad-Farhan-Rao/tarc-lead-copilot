import streamlit as st


def show_metrics(df):
    """
    Display dashboard KPI metrics.
    """

    total_leads = len(df)

    ready = len(
        df[df["Lead Status"] == "🟢 Ready for Outreach"]
    )

    research = len(
        df[df["Lead Status"] == "🟡 Needs More Research"]
    )

    weak = len(
        df[df["Lead Status"] == "🔴 Weak Lead"]
    )

    average_score = round(
        df["Lead Score"].mean(),
        1
    )

    average_confidence = round(
        df["Confidence Score"].mean(),
        1
    )

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    with col1:
        st.metric(
            "📊 Total Leads",
            total_leads
        )

    with col2:
        st.metric(
            "🟢 Ready",
            ready
        )

    with col3:
        st.metric(
            "🟡 Research",
            research
        )

    with col4:
        st.metric(
            "🔴 Weak",
            weak
        )

    with col5:
        st.metric(
            "⭐ Avg Score",
            average_score
        )
    with col6:
        st.metric(
            "🎯 Avg Confidence",
            f"{average_confidence}%"
        )
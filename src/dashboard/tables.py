import streamlit as st

def show_top_leads(df):
    """
    Display Top 10 highest scoring leads.
    """

    st.subheader("🏆 Top 10 Priority Leads")

    top10 = (
        df.sort_values(
            by=["Lead Score", "Research Complete %"],
            ascending=[False, False]
        )
        .head(10)
    )

    st.dataframe(
        top10[
            [
                "Company Name",
                "Lead Score",
                "Lead Status",
                "Research Complete %",
                "Contact Name",
                "Recommended Service"
            ]
        ]
    )

def show_ready_leads(df):
    """
    Display Top 10 leads that are ready for outreach.
    """

    ready_df = df[
        (df["Lead Score"] >= 90) &
        (df["Confidence Score"] >= 80) &
        (df["Verification Status"] == "🟢 Verified")
    ]

    ready_df = ready_df.sort_values(
        by="Lead Score",
        ascending=False
    ).head(10)

    st.subheader("📞 Top 10 Ready-to-Contact Leads")

    if ready_df.empty:
        st.info("No verified outreach-ready leads found.")
        return

    st.dataframe(
        ready_df[
            [
                "Company Name",
                "Lead Score",
                "Confidence Score",
                "Lead Status",
                "Contact Name",
                "Recommended Service"
            ]
        ]
    )

def show_weak_leads(df):
    """
    Display leads that should be removed
    or researched further.
    """

    weak_df = df[
        (df["Lead Score"] < 60) |
        (df["Confidence Score"] < 40)
    ]

    st.subheader("❌ Weak Leads")

    if weak_df.empty:
        st.success("No weak leads found.")
        return

    weak_df = weak_df.copy()

    def reason(row):

        reasons = []

        if row["Lead Score"] < 60:
            reasons.append("Low Score")

        if row["Confidence Score"] < 40:
            reasons.append("Low Confidence")

        if str(row["Contact Name"]).strip() == "":
            reasons.append("Missing Contact")

        if str(row["Source URL"]).strip() == "":
            reasons.append("No Source")

        return ", ".join(reasons)

    weak_df["Reason"] = weak_df.apply(reason, axis=1)

    st.dataframe(
        weak_df[
            [
                "Company Name",
                "Lead Score",
                "Confidence Score",
                "Reason"
            ]
        ]
    )
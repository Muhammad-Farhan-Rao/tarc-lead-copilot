from src.config import (
    HIGH_PRIORITY_SCORE,
    GOOD_PRIORITY_SCORE,
    MAX_EVIDENCE
)
import streamlit as st
import pandas as pd

from src.scoring.engine import explain_score
from src.lead_intelligence.executive_summary import (
    generate_executive_summary
)
from src.lead_intelligence.opportunity_insights import (
    generate_opportunity_insights
)


def show_lead_details(filtered_df):
    """
    Display complete information for one selected lead.
    """

    st.subheader("📋 Lead Details")

    selected_company = st.selectbox(
        "Select a company",
        filtered_df["Company Name"]
    )

    selected_lead = filtered_df[
        filtered_df["Company Name"] == selected_company
    ].iloc[0]

    # Everything else goes here...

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

    if selected_lead["Lead Score"] >= HIGH_PRIORITY_SCORE:
        st.success("🟢 Premium Business Opportunity")

    elif selected_lead["Lead Score"] >= GOOD_PRIORITY_SCORE:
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

    st.write(f"{evidence} / {MAX_EVIDENCE} pieces of evidence found")
    st.write("### 📂 Research Evidence")

    st.progress(evidence / MAX_EVIDENCE)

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

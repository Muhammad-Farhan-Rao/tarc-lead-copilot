import matplotlib.pyplot as plt
import streamlit as st


def show_charts(df):
    """
    Display dashboard charts.
    """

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

    # ------------------------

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
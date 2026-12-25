
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Programme Discovery Dashboard",
    layout="wide"
)

st.title("Programme Discovery & Business Case")

st.caption(
    "IIIT Hyderabad – Digital Education Programme"
)

st.header(
    "AI-Powered Cyber Defence & Security Operations"
)

st.write(
    "A proposed executive programme for "
    "cybersecurity professionals and technology leaders."
)

# Sidebar inputs

st.sidebar.header("Programme Assumptions")

fee = st.sidebar.number_input(
    "Programme Fee (₹)",
    min_value=50000,
    max_value=300000,
    value=120000,
    step=5000
)

cohort = st.sidebar.slider(
    "Expected Cohort Size",
    min_value=10,
    max_value=100,
    value=40
)

duration = st.sidebar.selectbox(
    "Programme Duration",
    ["3 Months", "4 Months", "6 Months"],
    index=1
)

# Revenue calculation

revenue = fee * cohort

# Executive metrics

col1, col2, col3 = st.columns(3)

col1.metric("Programme Fee", f"₹{fee:,.0f}")

col2.metric("Expected Participants", cohort)

col3.metric("Projected Gross Revenue", f"₹{revenue:,.0f}")

st.divider()

# Scenario analysis

st.subheader("Commercial Scenario Analysis")

df = pd.DataFrame({
    "Scenario": [
        "Conservative",
        "Base Case",
        "Optimistic"
    ],
    "Participants": [25, 40, 60]
})

df["Programme Fee"] = fee

df["Projected Revenue"] = (
    df["Participants"] * fee
)

st.dataframe(df, use_container_width=True)

fig = px.bar(
    df,
    x="Scenario",
    y="Projected Revenue",
    text="Projected Revenue",
    title="Revenue Potential by Cohort Size"
)

fig.update_traces(texttemplate="₹%{text:,.0f}")

st.plotly_chart(fig, use_container_width=True)

st.info(
    "All projections are illustrative and "
    "subject to market validation."
)

st.subheader("Proposed Target Audience")

st.markdown("""
- Cybersecurity Managers
- SOC Analysts and Team Leads
- Cloud Security Professionals
- Information Security Managers
- Technology Risk Professionals
""")

st.subheader("Strategic Recommendation")

st.write(
    "Validate enterprise demand, competitor pricing, "
    "curriculum differentiation and customer willingness "
    "to pay before launching the programme."
)

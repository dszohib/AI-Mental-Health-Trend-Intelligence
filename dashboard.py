import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Mental Health Trend Intelligence Dashboard")

df = pd.read_csv("data/regional_cases.csv")

st.metric("Total Records", len(df))

# Regional Heatmap
st.subheader("High Risk Case Heatmap")
pivot = df.pivot_table(
    values="high_risk_cases",
    index="region",
    columns="month",
    aggfunc="sum"
)

plt.figure(figsize=(10,5))
sns.heatmap(pivot, annot=True, fmt="d")
st.pyplot(plt)

# Monthly trend
st.subheader("Monthly Case Trend")
monthly = df.groupby("month")["total_cases"].sum()

plt.figure()
plt.plot(monthly.index, monthly.values)
st.pyplot(plt)
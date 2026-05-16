import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page title
st.title("COVID-19 Daily Analysis Dashboard")

# Load dataset
df = pd.read_csv("data/country_wise_latest.csv")

# Fill missing values
df.fillna(0, inplace=True)

# Show dataset preview
st.subheader("COVID-19 Dataset Preview")
st.write(df.head())

# -----------------------------
# Daily Cases Analysis
# -----------------------------
top_cases = df.sort_values(by="Confirmed", ascending=False).head(10)

st.subheader("Top 10 Countries - Daily Cases")

fig1, ax1 = plt.subplots(figsize=(10, 6))

sns.barplot(
    x="Confirmed",
    y="Country/Region",
    data=top_cases,
    palette="Reds_r",
    ax=ax1
)

ax1.set_xlabel("Daily Cases")
ax1.set_ylabel("Country")

st.pyplot(fig1)

# -----------------------------
# Daily Deaths Analysis
# -----------------------------
top_deaths = df.sort_values(by="Deaths", ascending=False).head(10)

st.subheader("Top 10 Countries - Daily Deaths")

fig2, ax2 = plt.subplots(figsize=(10, 6))

sns.barplot(
    x="Deaths",
    y="Country/Region",
    data=top_deaths,
    palette="Blues_r",
    ax=ax2
)

ax2.set_xlabel("Daily Deaths")
ax2.set_ylabel("Country")

st.pyplot(fig2)

# -----------------------------
# Daily Recovery Analysis
# -----------------------------
top_recovered = df.sort_values(by="Recovered", ascending=False).head(10)

st.subheader("Top 10 Countries - Daily Recovery")

fig3, ax3 = plt.subplots(figsize=(10, 6))

sns.barplot(
    x="Recovered",
    y="Country/Region",
    data=top_recovered,
    palette="Greens_r",
    ax=ax3
)

ax3.set_xlabel("Daily Recovery")
ax3.set_ylabel("Country")

st.pyplot(fig3)

st.success("COVID-19 Daily Analysis Completed!")
import streamlit as st 
import pandas as pd 
import seaborn as sns 
import matplotlib.pyplot as plt 

st.title("Student Performance Analysis")

# Load data 
df = pd.read_csv("data/Student_Performance_Dataset.csv")

# ----------------------------
# Dataset Preview 
# ----------------------------
st.subheader("Dataset Preview")
st.dataframe(df.head())

# ----------------------------
# Basic Info 
# ----------------------------
st.subheader("Basic Statistics") 
st.write(df.describe())

# ----------------------------
# Study Hours vs Final Percentage 
# ----------------------------
st.subheader("Study Hours vs Final Percentage")

fig1, ax1 = plt.subplots()
sns.scatterplot(
    x="Study_Hours_Per_Day",
    y="Final_Percentage",
    data=df, 
    ax=ax1
)
ax1.set_xlabel("Study Hours Per Day")
ax1.set_ylabel("Final Percentage")
st.pyplot(fig1)

# --------------------------------
# Attendance Impact 
# --------------------------------
st.subheader("Attendance vs Performance")

fig2, ax2 = plt.subplots()
sns.scatterplot(
    x="Attendance_Percentage", 
    y="Final_Percentage",
    data=df,
    ax=ax2
)

ax2.set_xlabel("Attendance Percentage") 
ax2.set_ylabel("Final Percentage")
st.pyplot(fig2)

# --------------------------------
# Subject-wise Average Scores
# --------------------------------
st.subheader("Average Score by subject") 

subject_avg = df[[
    "Math_Score",
    "Science_Score",
    "English_Score"
]].mean()

st.bar_chart(subject_avg)

# ------------------------------------------
# Internet Access  Impact 
# ------------------------------------------
st.subheader("Internet Access vs Final Percentage")

internet_avg = df.groupby(
    "Internet_Access"
    
)["Final_Percentage"].mean()

st.bar_chart(internet_avg)

# ------------------------------------------
# Extracurricular Activities Impact 
# -------------------------------------------
st.subheader("Extracurricular Activities vs Performance")

extra_avg = df.groupby(
    "Extracurricular_Activities" 
)["Final_Percentage"].mean()

st.bar_chart(extra_avg)

# ------------------------------------------
# Pass vs Fail Analysis
# ------------------------------------------
st.subheader("Pass vs Fail Analysis")
st.bar_chart(df["Pass_Fail"].value_counts())

# ------------------------------------------
# Performance Level Analysis 
# ------------------------------------------
st.subheader("Performance Level Analysis")
st.bar_chart(df["Performance_Level"].value_counts())
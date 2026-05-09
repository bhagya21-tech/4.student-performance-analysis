# Student Performance Dataset Analysis 🎓📊 

## Overview 
This Project analyzes student academic performance using demographic, academic, and lifestyle factors.
This goal is to understand what influences student success and identify meaningful patterns through exploratory data analysis and visual dashboards. 

The analysis is presented using an interactive **Streamlit dashboard**.

---

## Objectives 
- Analyze the impact of **study hours** and **attendance** on final performance.
- compare **subject-wise scores** (Math, Science, English)
- Study the influence of **internet access** and **extracurricualr activities**.
- Understand **pass vs fail** and **performance level** distribution

---

## Dataset 
**File:**  `student_performance_dataset.csv `


### Columns Used
- Studnet_ID 
- Age 
- Gender
- Class 
- Study_Hours_Per_Day
- Attendance_Percentage 
- Parental_Education
- Internet_Access 
- Etracurricular_Activities 
- Math_Score
- English_Score
- Previous_Year_Score
- Final_Percentage 
- Performance_Level
- Pass_Fail

---

## Tools & Technologies 
- Python 
- Pandas, NumPy
- Matplotlib, Seaborn
- Streamlit 

---

## Key Analysis Performed 
- Exploratory Data Analysis (EDA)
- Scatter plots for study hours and attendance vs performance
- Subject-wise average score comparison 
- Categorical analysis for internet access and extracurricular activities 
- Performance level and pass/fail distribution 

--- 

## Key Insights 
- Higher **study hours per day** generally lead to better final performance.
- **Attendance percentage** shows strong correlation with final scores 
- Students with **internet access** tend to perform better on average 
- Subject-wise analysis highlights performance gaps 
- Clear separation exists between **pass** and **fail** studnets 

---

## 📊 Dashboard Preview 

### Overall Dashboard 
![Dashboard Overiew](screenshots/dashboard_overview.png)

### Study Hours vs Final Performance
![Study Hours vs Performance](screenshots/study_hours_vs_final_percentage.png)

### Performance Level Distribution
![Performance Level Distribution](screenshots/performance_level_analysis.png)

### Pass vs Fail Analysis
![Pass vs Fail Analysis](screenshots/pass_vs_fail_analysis.png)

---

## How to run the Project 
```python
##1. Clone the repository 

git clone https://github.com/bhagya21-tech/4.student-performance-analysis.git



##2. Install dependencies 
pip install -r requirements.txt

##3. Run the Streamlit App 
streamlit run app.py
```
---


```
python
## Project Structure 

student-performance-analysis/
|
├──data/
   └── student_performance_dataset.csv
|
|
├── screenshots/
|    ├──dashboard_overview.png
|    ├──pass_vs_fail_analysis.png
|    ├──perfromance_level_analysis.png
|    └──study_hours_vs_final_percentage.png
├── app.py
├── requirements.txt
└── README.md
```
---
Author 
-
Bhagyashri Raut

Aspiring Data Analyst | Python | Data Visualization 

---


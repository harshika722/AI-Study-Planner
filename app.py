import streamlit as st
from datetime import datetime
import numpy as np
from sklearn.linear_model import LinearRegression
from collections import defaultdict
schedule = defaultdict(dict)



st.set_page_config(page_title="AI Study Planner")

# -------- SESSION STATE --------
if "subjects_list" not in st.session_state:
    st.session_state.subjects_list = []

# -------- PRIORITY FUNCTION --------
def get_priority(difficulty):
    if difficulty >= 4:
        return "High"
    elif difficulty >= 3:
        return "Medium"
    else:
        return "Low"
 # -------- TRAINING DATA --------
X_train = np.array([
    [5, 5, 40],
    [4, 10, 50],
    [3, 15, 60],
    [2, 20, 70],
    [1, 25, 80]
])

y_train = np.array([25, 18, 12, 8, 4])

model = LinearRegression()
model.fit(X_train, y_train)

# -------- UI --------
st.title("AI Study Planner")
st.write("Welcome! Make your study plan ")

subject = st.text_input("Enter Subject Name")
difficulty = st.slider("Select Difficulty Level", 1, 5)
past_score = st.slider("Past Performance Score (0-100)", 0, 100)
daily_hours = st.number_input("Daily Available Study Hours", 1, 12)
exam_date = st.date_input("Select Exam Date")

# -------- ADD SUBJECT --------
if st.button("Add Subject"):
    if subject:
        st.session_state.subjects_list.append({
            "Subject": subject,
            "Difficulty": difficulty,
            "PastScore": past_score
        })
        st.success("Subject Added ")
    else:
        st.warning("Please enter subject name")

# -------- SHOW SUBJECTS --------
if st.session_state.subjects_list:
    st.write("### Added Subjects")
    st.table(st.session_state.subjects_list)
    
   
   

# -------- GENERATE PLAN --------
if st.button("Generate Study Plan"):

    subjects = st.session_state.subjects_list
    total_days = (exam_date - datetime.today().date()).days

    if total_days <= 0:
        st.error("Exam date must be in the future!")
    else:
        total_available_hours = total_days * daily_hours

        # Step 1: Calculate weight
        total_weight = 0
        for sub in subjects:
            sub["Weight"] = sub["Difficulty"] * (100 - sub["PastScore"])
            total_weight += sub["Weight"]

        # Step 2: Calculate Recommended Hours
        for sub in subjects:
            if total_weight > 0:
                sub["RecommendedHours"] = round(
                    (sub["Weight"] / total_weight) * (total_days * daily_hours)
)
                
            else:
                sub["RecommendedHours"] = 0

        # Show recommended hours
        st.write("### Recommended Study Hours Per Subject")
        for sub in subjects:
            st.write(f"{sub['Subject']} → {sub['RecommendedHours']} hours")

        # Show updated table ONLY ONCE
        st.write("### Updated Subjects With AI Calculation")
        st.dataframe(subjects)

        # -------- DAILY PLAN --------
        plan_data = []
        for sub in subjects:
              total_hours = sub["RecommendedHours"]

              for i in range(total_hours):
                  day = (i % total_days) + 1
                  day_key = f"Day {day}"

                  if sub["Subject"] in schedule[day_key]:
                       schedule[day_key][sub["Subject"]] += 1
                  else:
                     schedule[day_key][sub["Subject"]] = 1


# Convert to display format
        display_data = []

        for day in schedule:
             for subject in schedule[day]:
                display_data.append({
                   "Day": day,
                   "Subject": subject,
                   "Hours": schedule[day][subject]
        })


        st.subheader("AI Generated Professional Study Schedule")
        st.dataframe(display_data)
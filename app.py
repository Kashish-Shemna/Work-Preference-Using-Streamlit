import streamlit as st
import pandas as pd
import pickle

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.set_page_config(page_title="Hybrid Work Predictor", layout="centered")

st.title("🏢 Hybrid Work Preference Predictor")
st.write("Select employee attributes and predict the preferred work mode.")

# Input section
AgeGroup = st.selectbox("Age Group", ["20-29", "30-39", "40-49", "50+"])
Department = st.selectbox("Department", ["IT", "Finance", "HR", "Sales"])
JobLevel = st.selectbox("Job Level", ["Junior", "Mid", "Senior"])
CommuteTime = st.selectbox("Commute Time", ["<15", "15-30", "30-60", ">60"])
TeamSize = st.selectbox("Team Size", ["Small", "Medium", "Large"])
PersonalityCluster = st.selectbox("Personality Cluster", ["P1", "P2", "P3"])
MeetingsPerWeek = st.selectbox("Meetings per Week", ["Low", "Medium", "High"])
ManagerSupport = st.selectbox("Manager Support", ["Low", "Average", "High"])
TaskIndependence = st.selectbox("Task Independence", ["Low", "Medium", "High"])

# Predict button
if st.button("Predict Work Mode"):
    input_data = {
        "AgeGroup": AgeGroup,
        "Department": Department,
        "JobLevel": JobLevel,
        "CommuteTime": CommuteTime,
        "TeamSize": TeamSize,
        "PersonalityCluster": PersonalityCluster,
        "MeetingsPerWeek": MeetingsPerWeek,
        "ManagerSupport": ManagerSupport,
        "TaskIndependence": TaskIndependence
    }

    df = pd.DataFrame([input_data])
    prediction = model.predict(df)[0]

    st.success(f"✅ Preferred Work Mode: **{prediction}**")

#to run the model, open terminal and type 'streamlit run app.py'
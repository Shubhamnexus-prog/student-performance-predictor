import streamlit as st
import pandas as pd
import pickle



with open("student_marks_model.pkl", "rb") as file:
    model = pickle.load(file)
st.title("📚 Student Performance Predictor")

hours = st.number_input("Study Hours per Week", min_value=0, max_value=50, value=10)

attendance = st.number_input("Attendance Rate (%)", min_value=0, max_value=100, value=80)

past_score = st.number_input("Past Exam Score", min_value=0, max_value=100, value=70)
if st.button("Predict Score"):

    data = pd.DataFrame({
        'Study_Hours_per_Week': [hours],
        'Attendance_Rate': [attendance],
        'Past_Exam_Scores': [past_score]
    })

    prediction = model.predict(data)

    st.success(f"Predicted Final Exam Score: {prediction[0]:.2f}")
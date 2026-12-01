import pandas as pd
from sklearn.linear_model import LogisticRegression
import streamlit as st

print("---Deploying My First Model to Web---")

st.title("🏫 Can student from IPS can pass his 10th board examination")

@st.cache_resource
def load_model():
    data=pd.read_csv("../../Refernce_files_for_testing/students_data.csv")
    X=data[["hours_studied","attendance_percent","previous_exam_score"]]
    y=data["result"]

    return LogisticRegression(max_iter=1000).fit(X,y)

model=load_model()


hours=st.slider("Hours_studied",0,10,5,step=1)
attendance_percent=st.slider("Attendance_percent",0,100,55)
marks=st.slider("previous_exam_score",0,100,35)

if st.button("Predict"):
    given_data=pd.DataFrame([[hours,attendance_percent,marks]],columns=["hours_studied","attendance_percent","previous_exam_score"])
    prediction=model.predict_proba(given_data)[0][1]  

    if prediction>=.5:
        st.success(f"  Will Pass- confident  {prediction:.1%}")
    else:
        st.error(f"  Will Fail- confident  {1-prediction:.1%}")

import streamlit as st
import pickle
import numpy as np
from datetime import date

# Load Model 
model = pickle.load(open("diabetes_model.pkl","rb"))

st.set_page_config(
    page_title="Diabetes Prediction App",
    layout="centered"
)

st.sidebar.title("Diabetes App")
st.sidebar.markdown("""
### Content
    - Home
    - Predict Diabetes
    - Book Appointment
                    
### About
    ML- Based diabetes prediction system
""")

st.markdown(
    """
    <style>
    .stApp {
    background-color: #2596be;
    }
    </style>
    """,
    unsafe_allow_html=True
)

col1, col2 = st.columns([5,1])

with col1:
    st.markdown(
    "<h1 style='text-align:center; color:#FCB9AA;'>Diabetes Prediction System</h1>",
    unsafe_allow_html=True
    )

with col2:
    st.image("https://static.vecteezy.com/system/resources/previews/042/674/248/non_2x/diabetes-blood-cartoon-character-with-glucometer-vector.jpg")

st.markdown("---")

st.markdown(
    "<h4 style='text-decoration:underline; color:#FFDBCC'>Enter Your Personal Details</h4>",
    unsafe_allow_html=True
)

name = st.text_input("Enter your name")
st.write(f"Hello {name}, Welcome to our Diabetes Prediction System!!!!")
phoneNum = st.text_input("Enter your phone no.")
if phoneNum:
    st.success("Your phone number has been saved")
email = st.text_input("Enter your email id")
if email:
    st.success("Your email id has been saved")
add = st.text_input("Enter your address")
if add:
    st.success("Your address has been saved")
gender = st.radio(
    "Select Your Gender",
    ["Male", "Female", "Other"]
)
if gender:
    st.success(f"Your gender has been saved: {gender}")

st.markdown(
    "<h4 style='text-decoration:underline; color:#FFDBCC'>Enter Your Health Details</h4>",
    unsafe_allow_html=True
)

pregnancies = st.number_input("Pregnancies",0,20)
glucose = st.number_input("Glucose Level", 50, 300)
bp = st.number_input("Blood Pressure", 30, 200)
skin = st.number_input("Skin Thickness", 0, 100)
insulin = st.number_input("Insulin Level", 0, 900)
bmi = st.number_input("BMI", 10.0, 70.0)
dpf = st.number_input("Diabetes PedigreeFunction", 0.0, 3.0)
age = st.number_input("Age", 1, 120)

if st.button("Predict Diabetes"):
    input_data = np.array([[pregnancies, glucose, bp, skin, insulin, bmi, dpf, age]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("The person has **Diabetes**")
    
        # Appointment Booking
        st.markdown(
        "<h4 style='text-decoration:underline;  color:#FFDBCC'>Book Doctor Appointment</h4>",
        unsafe_allow_html=True
        )
        patient_name = st.text_input("Patient Name")
        appointment_date = st.date_input(
            "Select Appointment Date",
             min_value=date.today()
            )
        doctor = st.selectbox(
            "Select Doctor",
            ["Dr.Sharma (Diabetologist)", "Dr. Mehta", "Dr. Rao", "Dr. Singh", "Dr. Malhorta"]
        )
        if st.button("Book Appointment"):
            st.success(f"Appointment booked for **{patient_name}** on **{appointment_date}**")
    else:
        st.success("You are not Diabetic. Keep maintaining a healthy lifestyle!")

st.markdown("---")

with st.expander("System Breif - Know More"):
    st.write("""
    **Diabetes Prediction System**
    - Built using Machine Learning (Logistic Regression)
    - Frontend developed using Streamlit
    - Predicts whether a person is diabetic based on medical parameters
    - Allows appointment booking if prediction is positive

    *This system is for educational purposes only and not a medical diagnosis.*
""")
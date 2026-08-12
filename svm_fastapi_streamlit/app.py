import streamlit as st
import requests

st.set_page_config(
    page_title="SVM Prediction",
    layout="wide"
)

st.title("Wine Quality Prediction (Red Wine)")

st.write("Input 11 Feature")

inputs=[]

for i in range(11):

    value=st.number_input(f"Feature {i+1}")

    inputs.append(value)

if st.button("Predict"):

    url="http://127.0.0.1:8000/predict"

    response=requests.post(

        url,

        json={
            "features":inputs
        }

    )

    hasil=response.json()

    st.success(f"Prediction : {hasil['prediction']}")

    st.metric("Probability",f"{hasil['probability']:.2%}")

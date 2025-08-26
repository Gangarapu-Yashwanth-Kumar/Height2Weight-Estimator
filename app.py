
import pickle
import numpy as np
import streamlit as st

# Load the saved model
filename = 'final_model.pkl'
with open(filename, 'rb') as file:
    loaded_model = pickle.load(file)

# Updated vibrant CSS for better visibility
st.markdown("""
    <style>
    .stApp {
        background-color: #f9f9fb;
        font-family: 'Segoe UI', sans-serif;
        padding: 25px;
    }
    .title {
        color: #1a1a1a;
        text-align: center;
        font-size: 38px;
        font-weight: bold;
        margin-bottom: 5px;
    }
    .text {
        color: #2e2e2e;
        text-align: center;
        font-size: 20px;
        margin-bottom: 25px;
    }
    .prediction {
        color: #0c4b33;
        text-align: center;
        font-size: 26px;
        font-weight: bold;
        padding: 20px;
        background-color: #b2f2bb;
        border-radius: 12px;
        margin-top: 25px;
    }
    .stButton > button {
        background-color: #198754;
        color: white;
        font-size: 17px;
        padding: 10px 22px;
        border-radius: 6px;
        border: none;
        transition: 0.3s ease;
    }
    .stButton > button:hover {
        background-color: #14532d;
        transform: scale(1.05);
    }
    </style>
""", unsafe_allow_html=True)

# Web App Content
st.markdown('<p class="title">SmartWeight: AI-Driven Weight Estimator</p>', unsafe_allow_html=True)
st.markdown('<p class="text">Input your height and let our intelligent system estimate your weight instantly.</p>', unsafe_allow_html=True)

# Input
default_height = 5.8
height_input = st.number_input("Enter the height in feet:", value=default_height, min_value=0.0)

# Prediction
if st.button('Predict'):
    height_input_2d = np.array(height_input).reshape(1, -1)
    predicted_weight = loaded_model.predict(height_input_2d)
    st.markdown(f'<p class="prediction">Predicted weight: {predicted_weight[0, 0]:.2f} kg</p>', unsafe_allow_html=True)

# Footer
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(
    "<div style='text-align: center; color: gray; font-size: 14px;'>"
    "Built with ❤️ using Streamlit | Yashwanth Kumar"
    "</div>",
    unsafe_allow_html=True
)

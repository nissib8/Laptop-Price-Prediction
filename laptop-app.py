import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("laptop_model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

st.title("💻 Laptop Price Predictor")

st.write("Enter laptop specifications")

ram = st.slider("RAM (GB)", 2, 64, 8)
weight = st.slider("Weight", 0.5, 5.0, 2.0)
inch = st.slider("Screen Size", 10.0, 20.0, 15.6)

# Create input dataframe
input_data = pd.DataFrame([[ram, weight, inch]],
                          columns=["Ram", "Weight", "Inches"])

# Match model columns
input_data = input_data.reindex(columns=columns, fill_value=0)

if st.button("Predict Price"):
    prediction = model.predict(input_data)
    st.success(f"Estimated Laptop Price: ₹{prediction[0]:,.2f}")
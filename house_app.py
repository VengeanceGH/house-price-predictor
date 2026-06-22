import streamlit as st
import joblib
import json
import pandas as pd

st.title("House Price Prediction")
st.write("Enter the house details below to get a price estimation.")

model = joblib.load('house_model.pkl')
with open("columns.json", "r") as f:
    columns = json.load(f)
    
col1, col2 = st.columns(2)

with col1:
    
    
    medinc = st.number_input("Median Income (in tens of thousands)", value=0.5)
    houseage = st.number_input("House Age", value=25.0)
    averooms = st.number_input("Average Rooms", value=0.5)
    avebedrms = st.number_input("Average Bedrooms", value = 1.0)
with col2:
    population = st.number_input("Population", value= 1000)
    aveoccup = st.number_input("Average Occupancy", value= 3.0)
    latitude = st.number_input("Latitude", value=34.0)
    longitude = st.number_input("Longitude", value = 118.0)

if st.button("Predict Price"):
    input_data = pd.DataFrame([[medinc, houseage, averooms, avebedrms, population, aveoccup, latitude, longitude]], columns=columns)
    prediction = model.predict(input_data)
    price = prediction[0]*100000
    st.success(f"Estimated House Price: %{price:,.2f}")
    st.balloons()

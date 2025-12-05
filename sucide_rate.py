import streamlit as st
import numpy as np
import pandas as pd
import joblib

# load model

model=joblib.load(r"C:\Users\Lenovo\streamlit site creating\xgb_model.pkl")
country_label=joblib.load(r"C:\Users\Lenovo\streamlit site creating\encode_country.pkl")
sex_label=joblib.load(r"C:\Users\Lenovo\streamlit site creating\encode_sex.pkl")
age_map=joblib.load(r"C:\Users\Lenovo\streamlit site creating\age_map.pkl")
scaler=joblib.load(r"C:\Users\Lenovo\streamlit site creating\scaler_suicide.pkl")

st.title('Suicide Rate Analysis and Prediction Using Machine Learning')
st.caption('For academic purpose only.')
st.write('Fill the details below')

#user input

country = st.selectbox("Select Country", country_label.classes_)

year =  st.number_input("Enter Year", min_value=1987, max_value=2016, value=2010, step=1)

sex = st.selectbox("Select Sex",sex_label.classes_)

age = st.selectbox("Select Age Category", list(age_map.keys()))
                       
suicide_no = st.number_input('Enter number of suicide death', min_value=0,max_value=22338,value=1000)

population = st.number_input('Population of this catogery', min_value=280,max_value=43800000,value=500000)

HDI_for_year =st.number_input('HDI(Human Development Index) for year',min_value=0.4,max_value=1.0,value=0.5)

gdp_per_capita=st.number_input('GDP per Capita(in usd)',min_value=251.0,max_value=126352.0,value=50000.0)

country =country_label.transform([country])[0]
sex =sex_label.transform([sex])[0]
age =age_map[age]

# predict

if st.button('Predict suicide rate'):
    prediction=model.predict(scaler.transform([[country, year, sex, age, population, HDI_for_year, gdp_per_capita]]))[0]
    st.success(f"suicide rate per 100k population:{prediction}")
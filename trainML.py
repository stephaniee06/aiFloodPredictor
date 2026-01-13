import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import google.generativeai as genai
import folium
from streamlit_folium import st_folium

GOOGLE_API_KEY = "AIzaSyBgHbWXHwr03IP6GO97MMacgtEvNQ9NMUc"
genai.configure(api_key=GOOGLE_API_KEY)

try:
    model_gemini = genai.GenerativeModel('gemini-flash-latest')
except:
    model_gemini = genai.GenerativeModel('gemini-pro')


@st.cache_data
def load_and_train():
    df = pd.read_csv('dataset(200).csv')
    X = df[['CH', 'SU', 'LH', 'KP', 'KA', 'TA']]
    y = df['SB']
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X, y)
    return model


ml_model = load_and_train()
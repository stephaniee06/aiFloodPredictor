import pandas as pd
import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import google.generativeai as genai
import folium
from streamlit_folium import st_folium

# Read CSV
df = pd.read_csv("data_finish.csv")

# Delete a column (example: column name 'age')
df = df.drop(columns=["date","Tn","Tx","ff_x","ddd_x","station_id","station_name","region_name"])

# Save back to CSV
df.to_csv("data_finish.csv", index=False)

df = df[['CH', 'SU', 'LH', 'KP', 'KA', 'TA', 'SB']]
print(df.columns.tolist())

df.to_csv("data_finish.csv", index=False)

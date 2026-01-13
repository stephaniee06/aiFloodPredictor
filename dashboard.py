import streamlit as st
import plotly.express as px
import pandas as pd
import folium
from streamlit_folium import st_folium

from trainML import ml_model, model_gemini


def show_dashboard():
    st.title("💧 Welcome to Jakarta FLood Predictor")
    st.write("Predicting flood possibility with high accurracy.")

    # CSS Custom untuk mengubah teks metric menjadi putih
    st.markdown("""
        <style>
        [data-testid="stMetricLabel"] {
            color: white !important;
        }
        [data-testid="stMetricValue"] {
            color: white !important;
        }
        </style>
        """, unsafe_allow_html=True)
    
    # Input area
    col1, col2, col3 = st.columns(3)
    with col1:
        ch = st.number_input("Curah Hujan (mm)", 0.0, 300.0, value=50.0)
        su = st.number_input("Suhu Udara (°C)", 20.0, 40.0, value=28.0)
    with col2:
        lh = st.number_input("Lama Hujan (Jam)", 0.0, 24.0, value=2.0)
        kp = st.number_input("Kelembapan (%)", 0.0, 100.0, value=80.0)
    with col3:
        ka = st.number_input("Kecepatan Angin (km/j)", 0.0, 100.0, value=15.0)
        ta = st.number_input("Tinggi Air (cm)", 0.0, 1200.0, value=200.0)

    if st.button("RUN PREDICTION"):
        prediksi = ml_model.predict([[ch, su, lh, kp, ka, ta]])
        prob = ml_model.predict_proba([[ch, su, lh, kp, ka, ta]])[0]
        
        c1, c2 = st.columns(2)
        with c1:
            if prediksi[0] == 1: st.error("🚨 POTENSI BANJIR")
            else: st.success("✅ KONDISI AMAN")
            peluang_banjir = prob[1] * 100
            st.metric("Potensi Banjir", f"{peluang_banjir:.1f}%")

        with c2:
            
            chart_data = pd.DataFrame({
                "Parameter": ["Curah Hujan", "Kelembapan", "Lama Hujan"],
                "Nilai": [ch, kp, lh * 10]
            })

            
            fig = px.pie(
                chart_data, 
                values='Nilai', 
                names='Parameter', 
                hole=0.5,
                color_discrete_sequence=['#4facfe', '#00f2fe', '#1837a2']
            )

            
            fig.update_layout(
                showlegend=True,
                paper_bgcolor='rgba(0,0,0,0)',  
                plot_bgcolor='rgba(0,0,0,0)',  
                
                legend=dict(
                    font=dict(color="white")
                ),
                
                font=dict(
                    color="white",
                    size=14
                ),
                margin=dict(t=0, b=0, l=0, r=0)
            )

            
            fig.update_traces(textinfo='percent+label', textfont_color="white")

            st.plotly_chart(fig, use_container_width=True)
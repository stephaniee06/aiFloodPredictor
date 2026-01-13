import streamlit as st
from trainML import ml_model, model_gemini
from dashboard import show_dashboard
from flood_map import show_flood_map
from chatbot import show_chatbot

# ================== THEME ==================
def apply_ocean_theme():
    st.markdown("""
    <style>
    /* ===== GLOBAL ===== */
    .stApp {
        background: linear-gradient(180deg, #1837a2 0%, #001274 100%);
        color: white;
    }

    header[data-testid="stHeader"] {
        display: none !important;
    }

    h1, h2, h3, p, span {
        color: #E6F1FF !important;
    }

    /* ===== SIDEBAR ===== */
    [data-testid="stSidebar"] {
        background-color: #b8ecff !important;
        padding: 0 !important; /* hilangkan padding default */
    }


    /* Styling judul sidebar, dibuat rata kiri dan beri padding kiri */
    [data-testid="stSidebar"] h2 {
        font-family: Arial, sans-serif !important;
        color: #001274 !important;
        font-weight: bold !important;
        text-align: left !important;
        padding-left: 12px;
        margin-bottom: 20px;
    }

    /* ===== RADIO MENU ===== */




    /* Container radio group tanpa padding agar full lebar */

    /* Label radio sebagai box biru dengan lebar penuh */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label {
        width: 100% !important;
        min-height: 52px;
        padding: 10px 40px;
        margin-bottom: 8px;
        background-color: rgba(0, 18, 116, 0.3);
        border-radius: 12px;
        display: flex;
        align-items: center;
        cursor: pointer;
        box-sizing: border-box;
        color: white;
    }
                
                

    /* Hover effect */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:hover {
        background-color: rgba(0, 18, 116, 0.15);
    }

    /* Active (selected) radio box */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:has(input:checked) {
        background-color: rgba(0, 180, 216, 0.45);
        color: white;
        font-weight: bold;
    }

    /* ===== BUTTON ===== */
    .stButton > button {
        background-color: #0077B6;
        color: white;
        border-radius: 25px;
        border: 2px solid #00B4D8;
        transition: 0.3s;
    }

    .stButton > button:hover {
        background-color: #00B4D8;
        transform: translateY(-2px);
    }

    /* ===== INPUT ===== */
    div.stNumberInput {
        background-color: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        border: 1px solid #4DA8DA;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# ================== APP ==================
st.set_page_config(page_title="FloodAI Ocean", layout="wide")
apply_ocean_theme()

with st.sidebar:
    st.markdown(
        "<h2>The Best Predictor</h2>",
        unsafe_allow_html=True
    )
    menu = st.radio("", ["Dashboard", "Flood Map", "Chat Bot"])

# ================== ROUTING ==================
if menu == "Dashboard":
    show_dashboard()
elif menu == "Flood Map":
    show_flood_map()
elif menu == "Chat Bot":
    show_chatbot()

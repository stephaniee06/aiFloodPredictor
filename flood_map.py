import streamlit as st
import folium
from streamlit_folium import st_folium

def show_flood_map():

    # ===================== GLOBAL CSS =====================
    st.markdown("""
    <style>
    /* ===== Judul & teks umum ===== */
    h1, h2, h3, h4, h5, h6, p, span, div {
        color: #E6F1FF;
    }

    /* ===== Map container ===== */
    .map-container {
        border: 2px solid #00F3FF;
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0px 0px 20px rgba(0, 243, 255, 0.4);
        margin: 0px 10px;
    }

    /* ===== Hilangkan padding samping ===== */
    [data-testid="stMainViewContainer"] [data-testid="stVerticalBlock"] > div {
        padding-left: 0rem;
        padding-right: 0rem;
    }

    /* ===== PAKSA SEMUA METRIC JADI PUTIH ===== */
    [data-testid="stMetric"] * {
        color: #FFFFFF !important;
    }

    [data-testid="stMetricLabel"] {
        color: #E6F1FF !important;
    }

    [data-testid="stMetricValue"] {
        font-weight: 700;
        font-size: 28px;
    }
    </style>
    """, unsafe_allow_html=True)
    # ======================================================

    # ===================== HEADER =====================
    st.markdown(
        "<h1 style='text-align:center; color:#00F3FF;'>📍 Live Flood Monitoring</h1>",
        unsafe_allow_html=True
    )
    st.markdown(
        "<p style='text-align:center;'>Klik pada titik untuk melihat detail peluang dan instruksi keamanan</p>",
        unsafe_allow_html=True
    )

    # ===================== MAP =====================
    m = folium.Map(
        location=[-6.2200, 106.8456],
        zoom_start=11,
        tiles="CartoDB positron",
        attr="© OpenStreetMap contributors, © CARTO"
    )

    flood_data = [
        {"loc": [-6.2339, 106.8622], "name": "Kampung Melayu", "chance": "85%", "warning": "Segera amankan surat berharga ke lantai 2 dan pantau tinggi air sungai.", "color": "#FF3131"},
        {"loc": [-6.1554, 106.9025], "name": "Kelapa Gading", "chance": "40%", "warning": "Waspada genangan di area parkir bawah tanah dan jalan utama.", "color": "#FFAC1C"},
        {"loc": [-6.2444, 106.8124], "name": "Petogogan", "chance": "75%", "warning": "Siapkan pompa darurat dan pastikan saluran air tidak tersumbat sampah.", "color": "#FF3131"},
        {"loc": [-6.3001, 106.8141], "name": "Cilandak Timur", "chance": "45%", "warning": "Hindari melintasi jalanan di dekat bantaran kali saat hujan deras.", "color": "#FFAC1C"},
        {"loc": [-6.1702, 106.8310], "name": "Gunung Sahari", "chance": "80%", "warning": "Status waspada, siapkan tas siaga bencana (obat, senter, dokumen).", "color": "#FF3131"},
        {"loc": [-6.1352, 106.8133], "name": "Pademangan", "chance": "90%", "warning": "Potensi banjir rob tinggi, pantau info dari BPBD secara berkala.", "color": "#FF3131"},
        {"loc": [-6.2147, 106.9453], "name": "Pulo Gadung", "chance": "50%", "warning": "Waspada bagi kendaraan rendah saat melintasi cekungan jalan.", "color": "#FFAC1C"},
        {"loc": [-6.1643, 106.7774], "name": "Kedoya Utara", "chance": "70%", "warning": "Pastikan aliran drainase lancar, siapkan sandbag jika air mulai naik.", "color": "#FF3131"},
        {"loc": [-6.2384, 106.8624], "name": "Bidara Cina", "chance": "85%", "warning": "Area rawan luapan kali, ikuti arahan petugas evakuasi setempat.", "color": "#FF3131"},
        {"loc": [-6.1585, 106.7289], "name": "Rawa Buaya", "chance": "88%", "warning": "Segera matikan aliran listrik jika air sudah menyentuh lantai rumah.", "color": "#FF3131"},
    ]

    for d in flood_data:
        folium.CircleMarker(
            location=d["loc"],
            radius=15,
            color=d["color"],
            stroke=False,
            fill=True,
            fill_opacity=0.2
        ).add_to(m)

        popup_html = f"""
        <div style="color:#001274; width:220px; font-family:Segoe UI;">
            <h4 style="margin-bottom:6px; color:#d32f2f;">{d['name']}</h4>
            <b>🌊 Peluang:</b> {d['chance']}<br><br>
            <div style="background:#fef2f2; padding:8px; border-left:4px solid #d32f2f;">
                <b>⚠️ Warning:</b><br>{d['warning']}
            </div>
        </div>
        """

        folium.CircleMarker(
            location=d["loc"],
            radius=7,
            popup=folium.Popup(popup_html, max_width=260),
            color=d["color"],
            weight=2,
            fill=True,
            fill_color=d["color"],
            fill_opacity=0.9
        ).add_to(m)

    st.markdown("<div class='map-container'>", unsafe_allow_html=True)
    st_folium(m, use_container_width=True, height=550, key="flood_map")
    st.markdown("</div>", unsafe_allow_html=True)

    # ===================== METRICS =====================
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Hotspots", len(flood_data))  # <<< ANGKA PUTIH

    with col2:
        st.markdown(
            "<p style='color:#FF3131; font-weight:bold;'>🔴 High Risk ( > 70% )</p>",
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            "<p style='color:#FFAC1C; font-weight:bold;'>🟠 Medium Risk (40–70%)</p>",
            unsafe_allow_html=True
        )

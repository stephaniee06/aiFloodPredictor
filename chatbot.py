import streamlit as st
from trainML import model_gemini

def show_chatbot():

    # ===================== CSS =====================
    st.markdown("""
    <style>
    /* Input chat */
    .stChatInput textarea {
        color: #001274 !important;
        background-color: #FFFFFF !important;
        border: 2px solid #00F3FF !important;
    }

    /* ===== ASSISTANT: paksa SEMUA teks jadi PUTIH ===== */
    [data-testid="stChatMessage"]:has([aria-label="Chat message from assistant"]) {
        color: #FFFFFF !important;
    }

    [data-testid="stChatMessage"]:has([aria-label="Chat message from assistant"]) * {
        color: #FFFFFF !important;
    }

    /* ===== USER ===== */
    [data-testid="stChatMessage"]:has([aria-label="Chat message from user"]) {
        color: #E6F1FF !important;
    }

    /* Bubble chat */
    [data-testid="stChatMessage"] {
        background-color: rgba(0, 243, 255, 0.1) !important;
        border-radius: 15px;
        margin-bottom: 10px;
        padding: 10px;
    }
    </style>
    """, unsafe_allow_html=True)
    # ===============================================

    st.title("💬 FloodAI Assistant")
    st.write("Tanyakan apa saja seputar banjir Jakarta kepada AI.")

    # Session state
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Tampilkan chat sebelumnya
    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    # Input user
    if prompt := st.chat_input("Ketik pesan ke FloodAI..."):
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        # Respon AI
        with st.chat_message("assistant"):
            try:
                full_prompt = (
                    "Anda adalah asisten ahli banjir Jakarta. "
                    "Gunakan bahasa yang ramah dan mudah dipahami.\n\n"
                    f"Pertanyaan: {prompt}"
                )

                response = model_gemini.generate_content(full_prompt)
                res_text = response.text

                st.markdown(res_text)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": res_text
                })

            except Exception as e:
                st.error(f"Gagal koneksi AI: {str(e)}")
                st.info("Pastikan API Key Gemini kamu sudah benar.")

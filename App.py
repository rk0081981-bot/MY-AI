import streamlit as st
import google.generativeai as genai

genai.configure(api_key=st.secrets["GEMINI_KEY"])

मॉडल = genai.GenerativeModel(
    model_name="gemini-3.5-flash-lite",
    system_instruction="तुम मेरे निजी सहायक हो। हमेशा हिंदी में, छोटे और साफ़ जवाब दो।",
)

st.title("मेरा अपना एआई")

if "चैट" not in st.session_state:
    st.session_state.चैट = मॉडल.start_chat(history=[])
    st.session_state.संदेश = []

for m in st.session_state.संदेश:
    st.chat_message(m["role"]).write(m["text"])

सवाल = st.chat_input("यहाँ लिखिए")
if सवाल:
    st.chat_message("user").write(सवाल)
    जवाब = st.session_state.चैट.send_message(सवाल).text
    st.chat_message("assistant").write(जवाब)
    st.session_state.संदेश += [
        {"role": "user", "text": सवाल},
        {"role": "assistant", "text": जवाब},
    ]

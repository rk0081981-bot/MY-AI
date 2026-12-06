import streamlit as st
import google.generativeai as genai
from gtts import gTTS
import speech_recognition as sr
import io

genai.configure(api_key=st.secrets["GEMINI_KEY"])

मॉडल = genai.GenerativeModel(
    model_name="gemini-3.5-flash-lite",
    system_instruction="तुम मेरे निजी सहायक हो। हमेशा हिंदी में, छोटे और साफ़ जवाब दो।",
)

st.title("मेरा अपना एआई")

if "चैट" not in st.session_state:
    st.session_state.चैट = मॉडल.start_chat(history=[])

ऑडियो = st.audio_input("माइक दबाकर बोलिए")

if ऑडियो is not None:
    पहचान = sr.Recognizer()
    with sr.AudioFile(io.BytesIO(ऑडियो.getvalue())) as स्रोत:
        डेटा = पहचान.record(स्रोत)
    try:
        सवाल = पहचान.recognize_google(डेटा, language="hi-IN")
        st.chat_message("user").write(सवाल)
        जवाब = st.session_state.चैट.send_message(सवाल).text
        st.chat_message("assistant").write(जवाब)
        आवाज़ = gTTS(जवाब, lang="hi")
        बफ़र = io.BytesIO()
        आवाज़.write_to_fp(बफ़र)
        st.audio(बफ़र.getvalue(), format="audio/mp3", autoplay=True)
    except Exception as e:
        st.write("समझ नहीं आया, फिर से बोलिए।")

import streamlit as st
from google import genai
from google.genai import types
from gtts import gTTS
import speech_recognition as sr
import io

client = genai.Client(api_key=st.secrets["GEMINI_KEY"])

st.title("मेरा अपना एआई")

if "चैट" not in st.session_state:
    st.session_state.चैट = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction="तुम मेरे निजी सहायक हो। हमेशा हिंदी में, छोटे और साफ़ जवाब दो।"
        ),
    )

ऑडियो = st.audio_input("माइक दबाकर बोलिए")

if ऑडियो is not None:
    पहचान = sr.Recognizer()
    with sr.AudioFile(io.Bytes

import streamlit as st
from google import genai
from google.genai import types
from gtts import gTTS
import speech_recognition as sr
import io

client = genai.Client(api_key=st.secrets["GEMINI_KEY"])

st.title("मेरा अपना एआई")

if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction="तुम मेरे निजी सहायक हो। हमेशा हिंदी में, छोटे और साफ़ जवाब दो।"
        ),
    )

audio = st.audio_input("माइक दबाकर बोलिए")

if audio is not None:
    rec = sr.Recognizer()
    with sr.AudioFile(io.BytesIO(audio.getvalue())) as src:
        data = rec.record(src)
    try:
        question = rec.recognize_google(data, language="hi-IN")
        st.chat_message("user").write(question)
        answer = st.session_state.chat.send_message(question).text
        st.chat_message("assistant").write(answer)
        speech = gTTS(answer, lang="hi")
        buf = io.BytesIO()
        speech.write_to_fp(buf)
        st.audio(buf.getvalue(), format="audio/mp3", autoplay=True)
    except Exception as e:
        st.write("गलती:", e)

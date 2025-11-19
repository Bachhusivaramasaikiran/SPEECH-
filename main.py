# speech_to_speech_app.py
import streamlit as st
import speech_recognition as sr
from gtts import gTTS
import os
import google.generativeai as genai
from dotenv import load_dotenv
from io import BytesIO
from pydub import AudioSegment
from pydub.playback import play

# -----------------------------
# 🔹 Load Gemini API key
# -----------------------------
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# -----------------------------
# 🎨 Streamlit App UI
# -----------------------------
st.title("🗣️ Speech-to-Speech Assistant using Gemini AI")

st.write("🎤 Speak something — I'll listen, understand, and reply with a voice!")

# -----------------------------
# 🎧 Record Speech
# -----------------------------
if st.button("Start Speaking"):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Listening... please speak clearly.")
        audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)

    try:
        text = recognizer.recognize_google(audio)
        st.success(f"🗣️ You said: {text}")

        # -----------------------------
        # 💬 Generate AI Response
        # -----------------------------
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(f"You are a helpful AI assistant. Reply briefly to: {text}")

        ai_reply = response.text
        st.write("🤖 Gemini says:", ai_reply)

        # -----------------------------
        # 🔊 Convert to Speech
        # -----------------------------
        tts = gTTS(ai_reply)
        tts.save("reply.mp3")

        # Play audio in Streamlit
        audio_file = open("reply.mp3", "rb")
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format="audio/mp3")

    except sr.UnknownValueError:
        st.error("Sorry, I couldn’t understand your voice.")
    except sr.RequestError:
        st.error("Speech Recognition service is not available.")
    except Exception as e:
        st.error(f"Error: {e}")



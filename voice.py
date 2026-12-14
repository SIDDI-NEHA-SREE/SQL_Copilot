import io

def transcribe_audio(audio_bytes: bytes, mime_type: str = ""):
    """Transcribe recorded audio using SpeechRecognition's online recognizer."""
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        # Streamlit audio_input commonly supplies WAV; convert other formats with pydub if installed.
        audio_file = io.BytesIO(audio_bytes)
        with sr.AudioFile(audio_file) as source:
            audio = recognizer.record(source)
        text = recognizer.recognize_google(audio)
        return text, None
    except ImportError:
        return None, "Voice transcription package is not installed. Run: pip install SpeechRecognition. For browser recordings, WAV support is recommended."
    except Exception as exc:
        return None, f"Could not transcribe recording ({type(exc).__name__}). Try a clearer recording or type the request."

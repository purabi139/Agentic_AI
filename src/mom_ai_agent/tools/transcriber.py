import openai
import os
from dotenv import load_dotenv
load_dotenv()

def transcribe_audio(audio_filepath:str) -> str:
    client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    try:
        with open(audio_filepath, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
                language="en",
            )
            return transcript.text
    except Exception as e:
        print(f"Error transcribing audio: {e}")
        return None
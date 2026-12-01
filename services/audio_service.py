import os
import requests
import base64
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class AudioService:
    def __init__(self):
        self.groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.sarvam_api_key = os.getenv("SARVAM_API_KEY")
        self.sarvam_url = "https://api.sarvam.ai/text-to-speech"

    def transcribe_audio(self, file_path, language=None):
        """Transcribe audio using Groq Whisper Large v3 Turbo."""
        with open(file_path, "rb") as file:
            transcription = self.groq_client.audio.transcriptions.create(
                file=(file_path, file.read()),
                model="whisper-large-v3-turbo",
                language=language, # e.g., 'hi', 'kn', 'en'
                response_format="json",
                temperature=0.0
            )
        return transcription.text

    def synthesize_speech(self, text, language_code, speaker="shubh"):
        """Synthesize speech using Sarvam AI Bulbul v3."""
        # Map simple codes to Sarvam format
        lang_map = {
            "hi": "hi-IN",
            "kn": "kn-IN",
            "en": "en-IN"
        }
        target_lang = lang_map.get(language_code, language_code)

        headers = {
            "api-subscription-key": self.sarvam_api_key,
            "Content-Type": "application/json"
        }
        
        payload = {
            "inputs": [text],
            "target_language_code": target_lang,
            "speaker": speaker,
            "model": "bulbul:v3",
            "pace": 1.0
        }
        
        response = requests.post(self.sarvam_url, json=payload, headers=headers)
        
        if response.status_code == 200:
            res_json = response.json()
            audios = res_json.get("audios", [])
            if not audios:
                raise Exception("Sarvam API returned success but no audio data. Text might be too short or invalid.")
            return base64.b64decode(audios[0])
        else:
            raise Exception(f"Sarvam API Error: {response.status_code} - {response.text}")

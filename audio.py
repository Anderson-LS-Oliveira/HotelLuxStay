from groq import Groq
import tempfile
import os

from config import GROQ_API_KEY

# ======================================
# CLIENTE
# ======================================

client = Groq(
    api_key=GROQ_API_KEY
)

# ======================================
# TRANSCRIÇÃO
# ======================================

def transcrever_audio(audio_bytes, extensao):

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=extensao
    ) as tmp:

        tmp.write(audio_bytes)

        caminho = tmp.name

    with open(caminho, "rb") as audio_file:

        transcription = client.audio.transcriptions.create(
            file=audio_file,
            model="whisper-large-v3",
            response_format="json",
            temperature=0
        )

    os.remove(caminho)

    return transcription.text
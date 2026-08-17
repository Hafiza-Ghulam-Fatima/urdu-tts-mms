"""
MMS-TTS Urdu backend.

Run locally:
    uvicorn app:app --reload --port 8000

Endpoint:
    POST /synthesize
    body: {"text": "...", "input_mode": "urdu" | "roman"}
    returns: audio/wav bytes
"""

import io
from pathlib import Path

import torch
import scipy.io.wavfile
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel
from transformers import VitsModel, AutoTokenizer

from roman_to_urdu import roman_to_urdu

app = FastAPI(title="Urdu TTS API")

# Allow the local frontend (any origin — fine for local testing) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_NAME = "facebook/mms-tts-urd-script_arabic"

print("Loading MMS-TTS Urdu model... (first run downloads ~150-200MB)")
model = VitsModel.from_pretrained(MODEL_NAME)
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model.eval()
print("Model loaded.")


def normalize(text: str) -> str:
    """Clean up Urdu script variants (Arabic vs Urdu letter forms)."""
    replacements = {
        "ي": "ی", "ك": "ک", "ة": "ہ",
        "\u200c": "", "\u200d": "",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return " ".join(text.split()).strip()


class TTSRequest(BaseModel):
    text: str
    input_mode: str = "urdu"  # "urdu" or "roman"


@app.post("/synthesize")
async def synthesize(request: TTSRequest):
    text = request.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Text is empty")

    if request.input_mode == "roman":
        text = roman_to_urdu(text)

    text = normalize(text)
    if not text:
        raise HTTPException(status_code=400, detail="Nothing left to synthesize after processing")

    try:
        inputs = tokenizer(text, return_tensors="pt")
        with torch.no_grad():
            output = model(**inputs).waveform
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    buffer = io.BytesIO()
    scipy.io.wavfile.write(
        buffer,
        rate=model.config.sampling_rate,
        data=output.float().numpy().T,
    )

    return Response(content=buffer.getvalue(), media_type="audio/wav")


@app.get("/health")
async def health():
    return {"status": "ok", "model": MODEL_NAME}

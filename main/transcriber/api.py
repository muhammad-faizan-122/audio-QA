from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from faster_whisper import WhisperModel
import time
import base64
import uuid
import os


app = FastAPI()

# Load Whisper model once
print("Loading model...")
model = WhisperModel("small", device="cpu", compute_type="int8")
print("Model loaded.")


# Define request model
class AudioBase64Request(BaseModel):
    id: str = None  # ID for tracking
    audio_base64: str  # base64-encoded audio (WAV)
    task: str = "translate"  # Default task is translation
    lang: str = "ur"  # Default language is Urdu


@app.post("/transcribe/")
async def transcribe_audio(request: AudioBase64Request):
    try:
        print(f"🧠 Processing request in PID: {os.getpid()}")
        # Decode base64 audio
        audio_bytes = base64.b64decode(request.audio_base64)
    except Exception as e:
        raise HTTPException(status_code=400, detail="Invalid base64 audio") from e

    # Save to temporary file
    temp_filename = f"temp_{uuid.uuid4().hex}.wav"
    with open(temp_filename, "wb") as f:
        f.write(audio_bytes)

    try:
        # Transcription
        start_time = time.time()
        segments, info = model.transcribe(
            temp_filename, language=request.lang, task=request.task, beam_size=5
        )

        transcript = {
            "language": info.language,
            "transcription_time_sec": None,
            "segments": [],
            "id": request.id,
            "lang": request.lang,
            "task": request.task,
        }

        for i, segment in enumerate(segments):
            seg_start = time.time()
            print(segment)
            seg_end = time.time()
            print(f"Time to generate and print segment {i}: {seg_end - seg_start:.2f}s")

            transcript["segments"].append(
                {"start": segment.start, "end": segment.end, "text": segment.text}
            )
        total_time = time.time() - start_time
        transcript["transcription_time_sec"] = total_time
        return transcript

    finally:
        # Always clean up
        os.remove(temp_filename)

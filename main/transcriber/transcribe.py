import base64
import time
import uuid
import os
from faster_whisper import WhisperModel


class AudioTranscriber:
    def __init__(self, model_size="small", device="cpu", compute_type="int8"):
        print("Loading Whisper model...")
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)
        print("Model loaded.")

    def __call__(self, audio_base64: str, task="translate", lang="ur", id: str = None):
        try:
            print("🧠 Decoding audio...")
            audio_bytes = base64.b64decode(audio_base64)
        except Exception as e:
            raise ValueError("Invalid base64 audio data") from e

        # Save to temporary file
        temp_filename = f"temp_{uuid.uuid4().hex}.wav"
        with open(temp_filename, "wb") as f:
            f.write(audio_bytes)

        try:
            print("🔍 Starting transcription...")
            start_time = time.time()

            segments, info = self.model.transcribe(
                temp_filename, language=lang, task=task, beam_size=5
            )

            transcript = {
                "id": id,
                "language": info.language,
                "transcription_time_sec": None,
                "segments": [],
                "lang": lang,
                "task": task,
                "formatted_transcription": "",
            }
            formatted_segments = []

            for i, segment in enumerate(segments):
                # seg_start = time.time()
                # print(segment)
                # seg_end = time.time()
                # print(
                #     f"⏱️ Time to generate and print segment {i}: {seg_end - seg_start:.2f}s"
                # )

                transcript["segments"].append(
                    {"start": segment.start, "end": segment.end, "text": segment.text}
                )
                formatted_segments.append(
                    f"{segment.start}s - {segment.end}s: {segment.text}"
                )

            transcript["formatted_transcription"] = "\n".join(formatted_segments)

            total_time = time.time() - start_time
            transcript["transcription_time_sec"] = total_time
            print(f"✅ Transcription completed in {total_time:.2f} seconds.")
            return transcript

        finally:
            os.remove(temp_filename)
            print(f"🧹 Removed temp file: {temp_filename}")

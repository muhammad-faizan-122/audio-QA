import streamlit as st
import base64
import tempfile
from main.transcriber.transcribe import AudioTranscriber
from main.llm.ollama_infer import generate_response
from main.llm.prompt import get_qa_prompt


@st.cache_resource
def load_transcriber():
    return AudioTranscriber()


transcriber = load_transcriber()
OLLAMA_MODEL = "llama3.2:1b"

st.title("🎤 Audio Q&A App")

# Upload audio
audio_file = st.file_uploader("Upload your audio file (.wav)", type=["wav"])

# Input question
user_question = st.text_input("What do you want to ask about this audio?")

if st.button("Process"):
    if not audio_file or not user_question:
        st.warning("Please upload audio and type a question.")
    else:
        with st.spinner("Transcribing audio..."):
            # Save the uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
                tmp.write(audio_file.read())
                tmp_path = tmp.name

            # Convert to base64
            with open(tmp_path, "rb") as f:
                audio_base64 = base64.b64encode(f.read()).decode("utf-8")

            # Prepare request
            payload = {
                "audio_base64": audio_base64,
                "task": "transcript",  # or "transcribe" if needed
                "lang": "ur",  # Adjust as needed
                "id": tmp_path,
            }

            try:
                transcript_data = transcriber(
                    audio_base64=audio_base64, task="translate", lang="ur"
                )

                st.success("✅ Transcription completed.")
                st.subheader("📄 Transcript")
                st.text_area(
                    "Transcription",
                    value=transcript_data["formatted_transcription"],
                    height=200,
                )

            except Exception as e:
                st.error(f"Error during transcription: {e}")
                st.stop()

        with st.spinner("Generating answer using Ollama..."):
            prompt = get_qa_prompt(
                transcription=transcript_data["formatted_transcription"],
                queries=user_question,
            )
            print(f"LLM prompt: {prompt}")

            try:
                result = generate_response(model=OLLAMA_MODEL, prompt=prompt)
                answer = result.get("response", "[No answer returned]")
                st.subheader("💬 Answer to your question")
                st.write(answer)
            except Exception as e:
                st.error(f"Error from Ollama: {e}")

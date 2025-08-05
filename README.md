# 🎧 Audio Q\&A App

This app allows users to upload an audio file and ask questions about its content. The app:

1. Transcribes the audio using [Whisper](https://github.com/openai/whisper)
2. Answers user questions based on the transcription using a local LLM via [Ollama](https://ollama.com/)

---

## 🚀 Features

* Upload any audio file (e.g., `.wav`)
* Ask questions related to the audio content
* Uses a small on-device language model for answering questions (no cloud API needed)
* Simple web interface built with Streamlit

---

## 🛠️ Installation & Setup

1. **Create a virtual environment**
   (Recommended to isolate dependencies)

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install required Python packages**

   ```bash
   pip install -r requirements.txt
   ```

3. **Install and set up Ollama**

   * [Download Ollama](https://ollama.com/download) for your OS
   * Pull the LLM model used in this app:

     ```bash
     ollama pull llama3.2:1b
     ```

4. **Run the app**

   ```bash
   streamlit run app.py
   ```

---

## 🧠 Tech Stack

* **Transcription**: [`faster-whisper`](https://github.com/guillaumekln/faster-whisper)
* **LLM**: Local LLM using [Ollama](https://ollama.com/)
* **Frontend**: [Streamlit](https://streamlit.io/)

---

## 📈 Future Improvements

* Switch to **larger Whisper models** for better transcription accuracy
* Use **more advanced LLMs** for better understanding and answers
* Enable **GPU acceleration** for faster inference
* Add **multi-language support** and **speaker diarization**
* Improve **UI/UX** for better user experience

---

## 📌 Notes

* Tested using **CPU-only** setup
* Current model: `llama3.2:1b` (compact, local model)
* App is designed to run **fully offline** — no internet required after setup

---


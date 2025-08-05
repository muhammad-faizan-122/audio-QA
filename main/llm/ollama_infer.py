import ollama
import time


def generate_response(model: str, prompt: str) -> dict:
    """Generate response from the Ollama model with timing and exception handling."""
    try:
        start = time.time()
        response = ollama.generate(model=model, prompt=prompt)
        end = time.time()
        print(f"Time taken: {end - start:.2f} seconds")
        return response.model_dump()

    except ollama.ResponseError as e:
        print(f"[❌] Ollama Response Error: {e.error} (Status Code: {e.status_code})")

        if e.status_code == 404:
            print("[ℹ️] Model not found. Pulling model...")
            pull_model(model)
            return generate_response(model, prompt)  # Retry after pulling

        raise  # Reraise for any other unhandled status code


def pull_model(model: str):
    """Pull the model from Ollama server if not available."""
    try:
        ollama.pull(model)
        print(f"[✅] Successfully pulled model: {model}")
    except Exception as e:
        print(f"[❌] Failed to pull model '{model}': {e}")
        raise

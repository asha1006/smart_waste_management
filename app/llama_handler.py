# app/llama_handler.py
from llama_cpp import Llama
import os

# Path to your downloaded LLaMA GGUF model
MODEL_PATH = r"C:\asha\ai_models\llama\Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf"

# Initialize LLaMA model once
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=4096,         # Context length (adjust if needed)
    n_threads=8,        # Use your system's CPU core count
    temperature=0.7,
    top_p=0.9,
    verbose=False
)

def get_llama_response(prompt: str, max_tokens=512) -> str:
    """
    Generate a response from the LLaMA 3.1 local model based on the input prompt.
    """
    try:
        full_prompt = f"[INST] {prompt} [/INST]"
        result = llm(
            prompt=full_prompt,
            max_tokens=max_tokens,
            stop=["</s>"]
        )
        return result["choices"][0]["text"].strip()
    except Exception as e:
        return f"❌ Error in LLaMA response: {e}"

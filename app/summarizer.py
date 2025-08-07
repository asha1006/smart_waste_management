# app/summarizer.py
from llama_handler import get_llama_response

def get_summary(waste_type):
    prompt = f"Give environmental precautions and health hazards for disposing of {waste_type} waste."
    return get_llama_response(prompt)

import ollama

MODEL = "mistral:7b"


class LLM:
    
    def __init__(self, temperature=0.3):
        self.temperature = temperature
    
    def chat(self, prompt):
        response = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prompt}], options= {"temperature": self.temperature})
        return response["message"]["content"]

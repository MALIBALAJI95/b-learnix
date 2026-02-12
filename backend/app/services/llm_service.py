from typing import List, Dict, Any
import requests

class LLMService:
    def __init__(self, model_url: str):
        self.model_url = model_url

    def generate_response(self, prompt: str) -> str:
        response = requests.post(self.model_url, json={"prompt": prompt})
        response_data = response.json()
        return response_data.get("generated_text", "")

    def batch_generate_responses(self, prompts: List[str]) -> List[str]:
        responses = []
        for prompt in prompts:
            response = self.generate_response(prompt)
            responses.append(response)
        return responses

    def get_model_info(self) -> Dict[str, Any]:
        response = requests.get(f"{self.model_url}/info")
        return response.json() if response.status_code == 200 else {}
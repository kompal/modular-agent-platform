import requests

AI_SERVICE_URL = "https://api.fake-ai-service.com/v1/process"

class AIService:
    def __init__(self, api_key):
        self.api_key = api_key

    def call_ai_service(self,text_to_process):
        """
        This endpoint receives text, sends it to an AI service for processing,
        and returns the result.
        :param API_KEY:
        :param text_to_process:
        :return:
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "text": text_to_process
        }
        response = requests.post(AI_SERVICE_URL, headers=headers, json=payload, timeout=10)  # Added timeout
        response.raise_for_status()
        return response.json()

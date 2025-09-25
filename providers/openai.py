import openai
from typing import Dict, Any

from .base import BaseLLMProvider, LLMResponse

class OpenAIProvider(BaseLLMProvider):
    """
    An implementation of the BaseLLMProvider for OpenAI models.
    It now receives its API key during initialization.
    """
    def __init__(self, api_key: str, model: str = "text-davinci-003"):
        self.model = model
        # The client is initialized with the key provided from our config.
        # In a real app, you would use the modern client:
        # self.client = openai.OpenAI(api_key=api_key)
        openai.api_key = api_key # For older library versions

    def generate(self, prompt: str, **kwargs) -> LLMResponse:
        try:
            response = openai.Completion.create(
                model=self.model,
                prompt=prompt,
                temperature=kwargs.get("temperature", 0.7),
                max_tokens=kwargs.get("max_tokens", 150)
            )
            return LLMResponse(
                content=response.choices[0].text.strip(),
                model_name=self.model,
                input_tokens=response.usage.prompt_tokens,
                output_tokens=response.usage.completion_tokens,
                raw_response=response
            )
        except Exception as e:
            print(f"An error occurred with OpenAI: {e}")
            return LLMResponse(content=f"Error: {e}", model_name=self.model)

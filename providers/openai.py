import openai
from typing import Dict, Any

from .base import BaseLLMProvider, LLMResponse

class OpenAIProvider(BaseLLMProvider):
    """
    Concrete implementation of the BaseLLMProvider for OpenAI models.
    This class handles the specific logic required to interact with the OpenAI API.
    """
    def __init__(self, api_key: str, model: str = "text-davinci-003"):
        self.model = model
        # The client is initialized with the key provided from the application config.
        openai.api_key = api_key # For older library versions

    def generate(self, prompt: str, **kwargs) -> LLMResponse:
        """
        Calls the OpenAI API and adapts the response to our standard format.
        """
        try:
            response = openai.Completion.create(
                model=self.model,
                prompt=prompt,
                temperature=kwargs.get("temperature", 0.7),
                max_tokens=kwargs.get("max_tokens", 150)
            )

            # Adapt the unique OpenAI response to our standard LLMResponse object.
            return LLMResponse(
                content=response.choices[0].text.strip(),
                model_name=self.model,
                input_tokens=response.usage.prompt_tokens,
                output_tokens=response.usage.completion_tokens,
                raw_response=response
            )
        except Exception as e:
            # In a real app, you'd have more specific error handling here.
            print(f"An error occurred with OpenAI: {e}")
            return LLMResponse(content=f"Error: {e}", model_name=self.model)

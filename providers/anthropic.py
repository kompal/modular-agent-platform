import anthropic
from typing import Dict, Any

from .base import BaseLLMProvider, LLMResponse

class AnthropicProvider(BaseLLMProvider):
    """
    Concrete implementation of the BaseLLMProvider for Anthropic models.
    This class handles the specific logic for the Anthropic API.
    """
    def __init__(self, api_key: str, model: str = "claude-2.1"):
        self.model = model
        # In a real app, you would initialize the client with the key:
        # self.client = anthropic.Anthropic(api_key=api_key)

    def generate(self, prompt: str, **kwargs) -> LLMResponse:
        """
        Calls the Anthropic API and adapts the response.
        This adapter handles provider-specific details, like prompt formatting
        and different parameter names.
        """
        try:
            response = anthropic.completions.create(
                model=self.model,
                prompt=f"\n\nHuman: {prompt}\n\nAssistant:",
                temperature=kwargs.get("temperature", 0.7),
                max_tokens_to_sample=kwargs.get("max_tokens", 150)
            )

            # Adapt the unique Anthropic response to our standard LLMResponse.
            return LLMResponse(
                content=response.completion,
                model_name=self.model,
                raw_response=response
            )
        except Exception as e:
            print(f"An error occurred with Anthropic: {e}")
            return LLMResponse(content=f"Error: {e}", model_name=self.model)

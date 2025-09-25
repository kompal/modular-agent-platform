from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, Any

# This is our standardized response object.
# No matter the provider, the rest of our app will always get an object like this.
@dataclass
class LLMResponse:
    """A standard data structure for LLM responses."""
    content: str
    model_name: str
    # It's useful to know the token counts for cost analysis and evaluation
    input_tokens: int | None = None
    output_tokens: int | None = None
    # We keep the original, raw response for deep debugging and logging
    raw_response: Dict[str, Any] | None = None

class BaseLLMProvider(ABC):
    """
    The abstract "contract" for all LLM providers.

    It ensures every provider we implement has the same standard methods,
    allowing our application to switch between them seamlessly.
    """

    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> LLMResponse:
        """
        Generates a response from the LLM.

        This is the standard method our application will always call.
        The `**kwargs` allows for provider-specific parameters like
        'temperature' or 'max_tokens'.
        """
        pass

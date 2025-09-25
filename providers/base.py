from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class LLMResponse:
    content: str
    model_name: str
    input_tokens: int | None = None
    output_tokens: int | None = None
    raw_response: Dict[str, Any] | None = None

class BaseLLMProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> LLMResponse:
        pass

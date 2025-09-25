import openai # Assumes the OpenAI client library is installed
from typing import Dict, Any

# We import the contract (BaseLLMProvider) and the standard response (LLMResponse)
from llm_base import BaseLLMProvider, LLMResponse

class OpenAIProvider(BaseLLMProvider):
    """
    A concrete implementation of the BaseLLMProvider for OpenAI models.

    This class handles the specific logic required to interact with the
    OpenAI API, adapting its unique request/response format to our
    application's standard interface.
    """
    def __init__(self, model: str = "text-davinci-003"):
        # We can set a default model or allow it to be configured on instantiation.
        self.model = model
        # In a real app, you would initialize the client with the API key here:
        # self.client = openai.OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

    def generate(self, prompt: str, **kwargs) -> LLMResponse:
        """
        Calls the OpenAI API and adapts the response to our standard format.

        Args:
            prompt: The complete prompt to send to the model.
            **kwargs: Provider-specific parameters like 'temperature', 'max_tokens'.

        Returns:
            An LLMResponse object containing the standardized output.
        """
        try:
            # This is where we interact with the specific provider's library.
            # In a real modern app, this would be `self.client.completions.create(...)`
            response = openai.Completion.create(
                model=self.model,
                prompt=prompt,
                temperature=kwargs.get("temperature", 0.7), # Use kwargs with defaults
                max_tokens=kwargs.get("max_tokens", 150)
            )

            # This is the "adapter" part: converting the unique OpenAI response
            # into our application's standard LLMResponse object.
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
            # We can still return a standard response object for errors.
            return LLMResponse(content=f"Error: {e}", model_name=self.model)

import json
from typing import Dict, Any

# Import the centralized settings
from config import settings
from providers.base import BaseLLMProvider, LLMResponse
from providers.openai import OpenAIProvider
from providers.anthropic import AnthropicProvider

# --- Database Connection (Placeholder) ---
def get_agent_config_from_db(agent_id: str) -> Dict[str, Any] | None:
    print(f"DATABASE: Querying for agent_id: {agent_id}")
    if agent_id == "customer_support_gpt":
        return {
            "provider": "openai",
            "model_name": "text-davinci-003",
            "prompt_template": "You are a helpful customer support agent... User Question: {user_question} Answer:",
            "parameters": {"temperature": 0.7, "max_tokens": 150},
            "prompt_version_id": "pv_abc_123"
        }
    return None

# --- Updated Provider Factory ---
def get_provider(provider_name: str) -> BaseLLMProvider:
    """
    Returns an instance of the specified LLM provider, injecting the
    necessary API key from our centralized configuration.
    """
    if provider_name == "openai":
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not configured.")
        return OpenAIProvider(api_key=settings.OPENAI_API_KEY)
    
    elif provider_name == "anthropic":
        if not settings.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY is not configured.")
        return AnthropicProvider(api_key=settings.ANTHROPIC_API_KEY)
    
    else:
        raise ValueError(f"Unsupported provider: {provider_name}")

# --- The Main Orchestrator (No changes needed here) ---
def run_agent(agent_id: str, user_question: str) -> Dict[str, Any]:
    try:
        config = get_agent_config_from_db(agent_id)
        if not config:
            return {"success": False, "error": f"Agent '{agent_id}' not found or not active."}

        provider = get_provider(config["provider"])
        final_prompt = config["prompt_template"].format(user_question=user_question)
        llm_response = provider.generate(final_prompt, **config["parameters"])

        log_entry = {
            "agent_id": agent_id,
            "prompt_version_id": config["prompt_version_id"],
            "user_question": user_question,
            "llm_response": llm_response.__dict__
        }
        print(f"LOG: {json.dumps(log_entry, default=str)}")

        return {"success": True, "llm_response": llm_response}

    except Exception as e:
        print(f"ERROR: An unexpected error occurred in run_agent: {e}")
        return {"success": False, "error": str(e)}

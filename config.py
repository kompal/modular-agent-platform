import os
from dotenv import load_dotenv

# Load environment variables from a .env file for local development
load_dotenv()

class Settings:
    """
    Centralized, typed configuration class for the application.
    Reads settings from environment variables, providing a single source of truth.
    """
    # --- Application Settings ---
    ENVIRONMENT: str = os.environ.get("ENVIRONMENT", "development")
    DEBUG_MODE: bool = os.environ.get("DEBUG_MODE", "True") == "True"

    # --- API Security ---
    # API key for clients authenticating with our service
    AGENT_PLATFORM_API_KEY: str = os.environ.get("AGENT_PLATFORM_API_KEY", "sk_dev_defaultkey")

    # --- Database Settings ---
    DATABASE_URL: str = os.environ.get("DATABASE_URL", "postgresql://user:password@localhost:5432/agents_db")

    # --- LLM Provider API Keys ---
    OPENAI_API_KEY: str | None = os.environ.get("OPENAI_API_KEY")
    ANTHROPIC_API_KEY: str | None = os.environ.get("ANTHROPIC_API_KEY")

# Create a single, importable instance of the settings
settings = Settings()

# --- Validation ---
# Ensure critical secrets are set in a production environment.
if settings.ENVIRONMENT == "production":
    if not settings.OPENAI_API_KEY or not settings.ANTHROPIC_API_KEY:
        raise ValueError("In production, OPENAI_API_KEY and ANTHROPIC_API_KEY must be set.")
    if settings.AGENT_PLATFORM_API_KEY == "sk_dev_defaultkey":
        raise ValueError("In production, a secure AGENT_PLATFORM_API_KEY must be set.")

import os
from dotenv import load_dotenv

# Load environment variables from a .env file for local development
load_dotenv()

class Settings:
    """
    A centralized, typed configuration class for the application.
    It reads settings from environment variables, providing a single source of truth.
    """
    # --- Application Settings ---
    # Use 'development', 'staging', or 'production'
    ENVIRONMENT: str = os.environ.get("ENVIRONMENT", "development")
    DEBUG_MODE: bool = os.environ.get("DEBUG_MODE", "True") == "True"

    # --- API Security ---
    # This is the API key clients will use to authenticate with our service
    AGENT_PLATFORM_API_KEY: str = os.environ.get("AGENT_PLATFORM_API_KEY", "sk_dev_defaultkey")

    # --- Database Settings ---
    # Connection string for our PostgreSQL database
    DATABASE_URL: str = os.environ.get("DATABASE_URL", "postgresql://user:password@localhost:5432/agents_db")

    # --- LLM Provider API Keys ---
    # These are the secret keys for the underlying LLM providers
    OPENAI_API_KEY: str | None = os.environ.get("OPENAI_API_KEY")
    ANTHROPIC_API_KEY: str | None = os.environ.get("ANTHROPIC_API_KEY")

# Create a single, importable instance of the settings
settings = Settings()

# --- Validation ---
# In a production environment, we must ensure critical secrets are set.
if settings.ENVIRONMENT == "production":
    if not settings.OPENAI_API_KEY or not settings.ANTHROPIC_API_KEY:
        raise ValueError("In production, OPENAI_API_KEY and ANTHROPIC_API_KEY must be set.")
    if settings.AGENT_PLATFORM_API_KEY == "sk_dev_defaultkey":
        raise ValueError("In production, a secure AGENT_PLATFORM_API_KEY must be set.")

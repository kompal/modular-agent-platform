# AI Agent Platform

This project is a production-ready, scalable platform for running and managing multiple AI agents. It provides a RESTful API for interacting with agents whose configurations (prompts, models, parameters) are stored in a database, allowing for rapid experimentation and versioning.

## Core Features

- **RESTful API**: A secure, versioned API for running agents and retrieving their configurations.
- **Database-Driven Agents**: Agent configurations are stored in a PostgreSQL database, enabling changes without code deployments.
- **Provider Abstraction**: A modular design allows for seamless switching between different LLM providers (e.g., OpenAI, Anthropic) without changing core logic.
- **Configuration Management**: A centralized configuration system using environment variables for security and flexibility.
- **Ready for Production**: Includes standards for dependencies, logging, and API design, ready to be deployed.

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL database

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Create a virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Set up the database:**
    - Connect to your PostgreSQL instance.
    - Run the schema definition file to create the necessary tables:
      ```sql
      \i database/schema.sql
      ```

4.  **Configure environment variables:**
    - Copy the example `.env.example` file to `.env`:
      ```bash
      cp .env.example .env
      ```
    - Edit the `.env` file to add your actual database URL, API keys, and other settings.

### Running the Application

Once the installation and configuration are complete, you can run the API server:

```bash
python app.py
```

The API will be available at `http://127.0.0.1:5001`.

## API Usage

All requests must include an `Authorization` header with your API key:

`Authorization: Bearer <your_agent_platform_api_key>`

### Run an Agent

- **Endpoint**: `POST /v1/agents/{agent_id}/run`
- **Body**:
  ```json
  {
    "user_question": "What is your return policy?"
  }
  ```

### Get Agent Details

- **Endpoint**: `GET /v1/agents/{agent_id}`

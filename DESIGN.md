# AI Agent Platform - Design Document

This document outlines the architectural decisions and design principles behind the AI Agent Platform. Its purpose is to guide future development and ensure the maintainability and scalability of the system.

## 1. Core Philosophy: Configuration as Data

The most critical design decision is to treat **Agent Configuration as Data, not Code**. Instead of hardcoding prompts, models, and parameters in Python files, all agent configurations are stored in a relational database.

**Why?**

- **Decoupling**: It decouples the work of prompt engineering and agent management from the application development lifecycle. Product managers, AI specialists, or other engineers can create, update, and version agents through a simple UI (or direct database access) without requiring a full code deployment.
- **Rapid Experimentation**: This architecture is optimized for a high volume of experiments. A/B testing different prompts or models becomes a matter of updating a database record.
- **Versioning and Evaluation**: Storing prompt history in the `prompt_versions` table is the foundation for all evaluation. By logging the `prompt_version_id` with every agent execution, we can reliably compare the performance of different versions and prevent regressions.

## 2. System Architecture: Separation of Concerns

The system is divided into distinct layers, each with a single responsibility.

![System Diagram](https://i.imgur.com/example.png)  <-- *Placeholder for a diagram*

1.  **API Layer (`app.py`)**: The public-facing gateway. Its only job is to handle HTTP requests, perform authentication, validate input, and route traffic to the appropriate service. It has no knowledge of how LLMs work.

2.  **Service Layer (`agent_runner.py`)**: The core orchestrator. It contains the business logic for running an agent. It fetches configuration from the database and delegates the actual LLM call to the provider layer.

3.  **Provider Abstraction Layer (`providers/`)**: This layer isolates the application from the specifics of third-party LLM libraries. 
    - **The Contract (`base.py`)**: Defines a standard interface (`BaseLLMProvider`) that all providers must implement. This guarantees that the Service Layer can interact with any provider in the same way.
    - **The Adapters (`openai.py`, `anthropic.py`)**: Each provider is a concrete implementation of the contract. It acts as an "adapter" that translates our application's standard request into the specific format required by the third-party API and translates the unique response back into our standard `LLMResponse` object.

4.  **Data Layer (`database/schema.sql`)**: The foundation of the system, defining the structure for storing and versioning agent configurations in PostgreSQL.

## 3. API Design: Secure and Managed

We have intentionally chosen a **Managed API** design over a stateless "pass-through" approach.

- **Endpoint**: `POST /v1/agents/{agent_id}/run`
- **Client Responsibility**: The client is only responsible for providing their API key and the dynamic input (e.g., `user_question`).
- **Server Responsibility**: The server is responsible for everything else: retrieving the correct prompt, model, and parameters; managing provider API keys; and executing the LLM call.

**Why?**

- **Security**: Client applications do not need access to powerful and expensive LLM provider keys. They only need a key for our platform, which we can manage and revoke.
- **Consistency and Control**: We guarantee that an agent runs with its approved, version-controlled configuration. This is essential for providing a reliable and predictable service.
- **Simplified Client Logic**: It makes integration incredibly simple for client teams, accelerating overall company velocity.

## 4. Configuration Management

All configuration is managed via environment variables, loaded and validated by `config.py`. This follows the [Twelve-Factor App](https://12factor.net/config) methodology.

- **Local Development**: Use a `.env` file (copied from `.env.example`).
- **Production**: Environment variables are injected directly by the deployment environment (e.g., Docker, Kubernetes, Heroku).

This approach ensures that no secrets are ever hardcoded or committed to version control.

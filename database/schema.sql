-- This schema is designed for PostgreSQL.
-- It decouples agent configuration from application code, enabling versioning and rapid experimentation.

-- Enable UUID generation
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Table to hold the main configuration for each agent
CREATE TABLE agents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    provider VARCHAR(50) NOT NULL, -- e.g., 'openai', 'anthropic'
    model_name VARCHAR(100) NOT NULL, -- e.g., 'gpt-4-turbo-preview'
    parameters JSONB, -- For provider-specific params like temperature, top_p
    active_prompt_version_id UUID, -- Can be NULL if no prompt is active yet
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Table to hold the version history of prompts for each agent
CREATE TABLE prompt_versions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    agent_id UUID NOT NULL REFERENCES agents(id) ON DELETE CASCADE,
    version_number INTEGER NOT NULL,
    prompt_template TEXT NOT NULL,
    notes TEXT, -- For developers to explain why a change was made
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    
    -- Ensure that the version number is unique for each agent
    UNIQUE(agent_id, version_number)
);

-- Add a foreign key constraint from agents to prompt_versions
-- This is done separately to avoid circular dependency issues during creation.
ALTER TABLE agents
ADD CONSTRAINT fk_active_prompt_version
FOREIGN KEY (active_prompt_version_id)
REFERENCES prompt_versions(id);

-- Automatically update the `updated_at` timestamp whenever an agent is modified
CREATE OR REPLACE FUNCTION trigger_set_timestamp()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = NOW();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER set_agents_timestamp
BEFORE UPDATE ON agents
FOR EACH ROW
EXECUTE FUNCTION trigger_set_timestamp();

-- You would then insert your agent configurations here, for example:
/*
WITH new_agent AS (
  INSERT INTO agents (name, description, provider, model_name, parameters)
  VALUES ('Customer Support GPT', 'Handles tier 1 customer questions.', 'openai', 'text-davinci-003', '{"temperature": 0.7, "max_tokens": 150}')
  RETURNING id
),
new_prompt AS (
  INSERT INTO prompt_versions (agent_id, version_number, prompt_template, notes)
  SELECT id, 1, 'You are a helpful customer support agent... User Question: {user_question} Answer:', 'Initial version' FROM new_agent
  RETURNING id
)
UPDATE agents SET active_prompt_version_id = (SELECT id FROM new_prompt) WHERE id = (SELECT id FROM new_agent);
*/

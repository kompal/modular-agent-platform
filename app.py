from functools import wraps
from flask import Flask, request, jsonify

from config import settings
import agent_runner

app = Flask(__name__)

def api_key_required(f):
    """A decorator to enforce API key authentication."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = None
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization'].split()
            if len(auth_header) == 2 and auth_header[0].lower() == 'bearer':
                api_key = auth_header[1]
        
        if not api_key or api_key != settings.AGENT_PLATFORM_API_KEY:
            return jsonify({"status": "error", "message": "Unauthorized. Invalid or missing API key."}), 401
        
        return f(*args, **kwargs)
    return decorated_function

@app.route("/v1/agents/<string:agent_id>", methods=['GET'])
@api_key_required
def get_agent_details(agent_id: str):
    """Retrieves the public configuration of a specific agent."""
    config = agent_runner.get_agent_config_from_db(agent_id)
    if not config:
        return jsonify({"status": "error", "message": f"Agent '{agent_id}' not found."}), 404
    
    # Expose only safe, public-facing details. Do not expose the prompt template.
    public_details = {
        "id": agent_id,
        "provider": config.get("provider"),
        "model_name": config.get("model_name"),
        "active_prompt_version_id": config.get("prompt_version_id")
    }
    return jsonify({"status": "success", "agent": public_details})

@app.route("/v1/agents/<string:agent_id>/run", methods=['POST'])
@api_key_required
def run_agent_endpoint(agent_id: str):
    """Executes the specified agent with user input."""
    data = request.get_json()
    if not data or "user_question" not in data:
        return jsonify({"status": "error", "message": "Invalid request body. 'user_question' is required."}), 400
    
    user_question = data["user_question"]
    
    # Delegate the core logic to the agent_runner service.
    result = agent_runner.run_agent(agent_id, user_question)
    
    if not result.get("success"):
        return jsonify({"status": "error", "message": result.get("error", "An internal error occurred.")}), 500

    llm_response = result["llm_response"]
    
    # Format the successful response according to the API design.
    api_response = {
        "status": "success",
        "agent_id": agent_id,
        "data": {
            "content": llm_response.content,
            "model_name": llm_response.model_name,
            "input_tokens": llm_response.input_tokens,
            "output_tokens": llm_response.output_tokens
        }
    }
    return jsonify(api_response)

if __name__ == '__main__':
    # In production, use a proper WSGI server like Gunicorn or uWSGI.
    app.run(debug=settings.DEBUG_MODE, port=5001)

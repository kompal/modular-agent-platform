import logging
import os
from flask import Flask, request, jsonify
import requests
from ai_service import AIService

app = Flask(__name__)


API_KEY = os.environ.get("AI_SERVICE_API_KEY")

def error_response(message,status_code=500,details=None):
    body = {"success":False , "error":message}
    if details:
        body["details"] = details
    return jsonify(body),status_code

@app.route('/process-text', methods=['POST'])
def process_text():
    """
    This endpoint receives text, sends it to an AI service for processing,
    and returns the result.
    """
    try:
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({"error": "Invalid input. 'text' field is required."}), 400
        text_to_process = data['text']

        if not API_KEY:
            return jsonify({"error": "AI service API key is not configured."}), 500

        ai_result = AIService(API_KEY).call_ai_service(text_to_process)
        return jsonify(ai_result)

    except requests.exceptions.HTTPError as e:
        logging.warning("HTTP error from AI service.")
        return error_response("Error from AI service.",e.response.status_code)

    except requests.exceptions.Timeout as e:
        logging.warning("Time out error from AI service.")
        return error_response("Error from AI service. Time out error",501)

    except requests.exceptions.RequestException as e:
        logging.warning("Request error from AI service.")
        return error_response("Error from AI service.",502)

    except Exception as e:
        logging.error(f"Unexpected error from AI service: {e}")
        return error_response("Unexpected error from AI service.",500)


if __name__ == '__main__':
    app.run(debug=True)

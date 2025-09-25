import unittest
from unittest.mock import patch,Mock
from ai_service import AIService

class TestAIService(unittest.TestCase):
    def setUp(self):
        self.api_key = "test_api_key"
        self.ai_service = AIService(self.api_key)
        self.text_to_process = "Test text"

    @patch("ai_service.requests.post")
    def test_call_ai_service_success(self,mock_post):
        mock_response = Mock()
        expected_json = {"result":"Test result"}
        mock_response.json.return_value = expected_json
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response

        result = self.ai_service.call_ai_service(self.text_to_process)
        mock_post.assert_called_once_with("https://api.fake-ai-service.com/v1/process",
                                          headers={
                                              "Authorization": f"Bearer {self.api_key}",
                                              "Content-Type": "application/json"
                                          },
                                          json={"text": self.text_to_process},
                                          timeout=10
                                          )
        print(f"kompal test result from test : {result}")
        self.assertEqual(result, expected_json)


if __name__ == "__main__":
    unittest.main()
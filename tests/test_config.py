import unittest
from unittest.mock import patch, MagicMock
import os
from jira_mcp.client import JiraClient

class TestJiraClientConfig(unittest.TestCase):

    def setUp(self):
        self.env_patcher = patch.dict(os.environ, {}, clear=True)
        self.env_patcher.start()
        self.client = JiraClient("https://jira.example.com", "user", "token")

    def tearDown(self):
        self.env_patcher.stop()

    @patch('jira_mcp.client.requests.get')
    def test_fetch_ticket_data_no_default_fields(self, mock_get):
        # Ensure no default fields env var is set
        if "JIRA_DEFAULT_FIELDS" in os.environ:
            del os.environ["JIRA_DEFAULT_FIELDS"]
        
        # Re-init client to pick up env var change (or lack thereof)
        client = JiraClient("https://jira.example.com", "user", "token")

        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.ok = True
        mock_response.json.return_value = {"fields": {}}
        mock_get.return_value = mock_response

        client.fetch_ticket_data('PROJ-1')
        
        # Verify call args
        args, _ = mock_get.call_args
        url = args[0]
        self.assertNotIn("fields=", url)

    @patch('jira_mcp.client.requests.get')
    def test_fetch_ticket_data_with_default_fields(self, mock_get):
        # Set default fields env var
        with patch.dict(os.environ, {"JIRA_DEFAULT_FIELDS": "summary,status"}):
            client = JiraClient("https://jira.example.com", "user", "token")
            
            mock_response = MagicMock()
            mock_response.status_code = 200
            mock_response.ok = True
            mock_response.json.return_value = {"fields": {}}
            mock_get.return_value = mock_response

            client.fetch_ticket_data('PROJ-1')
            
            # Verify call args
            args, _ = mock_get.call_args
            url = args[0]
            self.assertIn("fields=summary,status", url)

    @patch('jira_mcp.client.requests.get')
    def test_fetch_ticket_data_override_default(self, mock_get):
        with patch.dict(os.environ, {"JIRA_DEFAULT_FIELDS": "summary,status"}):
            client = JiraClient("https://jira.example.com", "user", "token")
            
            mock_response = MagicMock()
            mock_response.status_code = 200
            mock_response.ok = True
            mock_response.json.return_value = {"fields": {}}
            mock_get.return_value = mock_response

            # Explicitly pass fields, should override default
            client.fetch_ticket_data('PROJ-1', fields="description")
            
            # Verify call args
            args, _ = mock_get.call_args
            url = args[0]
            self.assertIn("fields=description", url)
            self.assertNotIn("summary,status", url)

if __name__ == '__main__':
    unittest.main()

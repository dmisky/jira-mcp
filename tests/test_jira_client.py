
import unittest
from unittest.mock import patch, MagicMock
from jira_mcp.client import JiraClient

class TestJiraClient(unittest.TestCase):

    def setUp(self):
        self.client = JiraClient("https://jira.example.com", "user", "token")

    @patch('jira_mcp.client.requests.get')
    def test_fetch_ticket_data_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.ok = True
        mock_response.json.return_value = {
            "fields": {'summary': 'Test Ticket', 'key': 'PROJ-1'}
        }
        mock_get.return_value = mock_response

        ticket_data = self.client.fetch_ticket_data('PROJ-1')
        self.assertEqual(ticket_data, {'summary': 'Test Ticket', 'key': 'PROJ-1'})
        mock_get.assert_called()

    @patch('jira_mcp.client.requests.get')
    def test_fetch_ticket_data_not_found(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        error_response = self.client.fetch_ticket_data('PROJ-1')
        self.assertEqual(error_response, {"error": "Ticket PROJ-1 not found."})

    @patch('jira_mcp.client.requests.get')
    def test_fetch_ticket_comments_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.ok = True
        mock_response.json.return_value = {
            "comments": [{'body': 'This is a comment.'}]
        }
        mock_get.return_value = mock_response

        comments = self.client.fetch_ticket_comments('PROJ-1')
        self.assertEqual(len(comments), 1)
        self.assertEqual(comments[0], {'body': 'This is a comment.'})

if __name__ == '__main__':
    unittest.main()

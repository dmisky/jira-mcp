
import requests


class JiraClient:
    def __init__(self, server_url: str, username: str, api_token: str, default_fields: str = None):
        self.server_url = server_url.rstrip('/')
        self.username = username
        self.api_token = api_token
        self.default_fields = default_fields

    def _get_headers(self):
        return {
            "Authorization": f"Bearer {self.api_token}",
            "Accept": "application/json"
        }

    def fetch_ticket_data(self, ticket_id: str, fields: str = None) -> dict:
        """
        Fetches a Jira ticket and returns its data as a dictionary.
        If 'fields' is provided, only those fields will be returned (comma-separated string).
        Uses default fields if not specified.
        """
        if fields is None and self.default_fields:
            fields = self.default_fields
            
        url = f"{self.server_url}/rest/api/2/issue/{ticket_id}"
        if fields:
            params = {"fields": fields}
        else:
            params = {}
        
        headers = self._get_headers()

        try:
            resp = requests.get(url, headers=headers, params=params)
            if resp.status_code == 404:
                return {"error": f"Ticket {ticket_id} not found."}
            if not resp.ok:
                return {"error": f"An error occurred: {resp.text}"}
            data = resp.json()
            return data.get("fields", {})
        except Exception as e:
            return {"error": f"Connection error: {str(e)}"}

    def fetch_ticket_comments(self, ticket_id: str) -> list:
        """
        Fetches all comments for a given Jira ticket.
        """
        url = f"{self.server_url}/rest/api/2/issue/{ticket_id}/comment"
        headers = self._get_headers()
        
        try:
            resp = requests.get(url, headers=headers)
            if resp.status_code == 404:
                return [{"error": f"Ticket {ticket_id} not found."}]
            if not resp.ok:
                return [{"error": f"An error occurred: {resp.text}"}]
            data = resp.json()
            return data.get("comments", [])
        except Exception as e:
            return [{"error": f"Connection error: {str(e)}"}]

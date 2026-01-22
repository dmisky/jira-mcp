
import os
import sys
from mcp.server.fastmcp import FastMCP
from .client import JiraClient

# Initialize FastMCP server
mcp = FastMCP("jira-mcp")

def get_client() -> JiraClient:
    url = os.environ.get("JIRA_SERVER_URL")
    username = os.environ.get("JIRA_USERNAME")
    token = os.environ.get("JIRA_API_TOKEN")
    default_fields = os.environ.get("JIRA_DEFAULT_FIELDS")
    
    if not url or not username or not token:
        raise ValueError("JIRA_SERVER_URL, JIRA_USERNAME, and JIRA_API_TOKEN environment variables must be set")
        
    return JiraClient(url, username, token, default_fields)

@mcp.tool()
async def get_jira_ticket(ticket_id: str) -> dict:
    """
    Retrieves the full JSON data for a single Jira ticket.

    :param ticket_id: The ID of the Jira ticket (e.g., 'PROJ-123').
    :return: A dictionary containing the raw ticket data from the Jira API.
    """
    client = get_client()
    return client.fetch_ticket_data(ticket_id)

@mcp.tool()
async def get_jira_ticket_comments(ticket_id: str) -> list:
    """
    Retrieves all comments from a specific Jira ticket.

    :param ticket_id: The ID of the Jira ticket (e.g., 'PROJ-123').
    :return: A list of comments, where each comment is a dictionary of raw data from the Jira API.
    """
    client = get_client()
    return client.fetch_ticket_comments(ticket_id)

def main():
    mcp.run()

if __name__ == "__main__":
    main()

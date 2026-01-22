
import subprocess
import json
import sys
import os
from dotenv import load_dotenv

# Load env vars from .env file for local debugging
load_dotenv()

# Set env vars if not present or override with .env values
env = os.environ.copy()
# Ensure these are set in your .env or environment
# env["JIRA_SERVER_URL"] = "..."
# env["JIRA_USERNAME"] = "..."
# env["JIRA_API_TOKEN"] = "..."

def test_server():
    print(f"Starting server process using {sys.executable}...")
    try:
        # Run via -m to ensure we use the same python environment
        # Usage: python3 debug_stdio.py
        process = subprocess.Popen(
            [sys.executable, "-m", "jira_mcp.server"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env
        )

        # JSON-RPC Initialize Request
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05", 
                "capabilities": {},
                "clientInfo": {"name": "test-client", "version": "1.0"}
            }
        }

        print("Sending initialize request...")
        stdout, stderr = process.communicate(input=json.dumps(init_request) + "\n", timeout=5)
        
        print(f"STDOUT: {stdout[:500]}") 
        print(f"STDERR: {stderr}")
        
        if "jsonrpc" in stdout and "result" in stdout:
            print("SUCCESS: Server responded to handshake.")
        else:
            print("FAILURE: Server did not respond as expected.")

    except subprocess.TimeoutExpired:
        print("TIMEOUT: Server did not respond in 5 seconds.")
        process.kill()
        out, err = process.communicate()
        print(f"Post-timeout stdout: {out}")
        print(f"Post-timeout stderr: {err}")
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    test_server()

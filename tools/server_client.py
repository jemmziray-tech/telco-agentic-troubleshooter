import requests
from typing import Dict, Any, Optional


class TelcoServerClient:
    """
    A client to interact with the Zindi Telco Agent Tool Server.
    Handles HTTP requests, Authorization headers, and tool execution.
    """

    def __init__(self, base_url: str, auth_token: str):
        # The base URL of the local or cloud server
        self.base_url = base_url.rstrip("/")

        # Challenge Rule: Each request must include the Authorization header
        self.headers = {
            "Authorization": f"Bearer {auth_token}",
            "Content-Type": "application/json",
        }

    def fetch_problem(self, problem_id: str) -> Optional[Dict[str, Any]]:
        """
        Fetches the details of a specific network troubleshooting task.
        """
        url = f"{self.base_url}/api/problems/{problem_id}"

        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()  # Raises an error for bad HTTP status codes
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Failed to fetch problem {problem_id}: {e}")
            return None

    def call_simulation_tool(
        self, tool_name: str, payload: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """
        Calls a specific tool on the server (e.g., a CLI command or wireless metric check).
        """
        url = f"{self.base_url}/api/tools/{tool_name}/execute"

        try:
            # We use POST to send the tool parameters (payload) to the server
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Tool execution failed for '{tool_name}': {e}")
            return {"error": str(e)}


# --- Example Usage (You can delete this part later) ---
if __name__ == "__main__":
    # Fake credentials for testing purposes
    TEST_URL = "http://localhost:8080"
    TEST_TOKEN = "your_secret_token_here"

    client = TelcoServerClient(base_url=TEST_URL, auth_token=TEST_TOKEN)
    print("Client initialized! Ready to connect to the Telco server.")

from typing import List, Dict, Optional


class AgentMemory:
    """
    Manages the conversation history and context for the Telco Troubleshooting Agent.
    Maintains the sequence of thoughts, actions, and tool observations.
    """

    def __init__(self, system_prompt: str = ""):
        self.system_prompt = system_prompt
        self.history: List[Dict[str, str]] = []
        # Initialize memory immediately upon creation
        self.reset()

    def reset(self) -> None:
        """Clears the memory and re-inserts the system prompt. Used between different tasks."""
        self.history = []
        if self.system_prompt:
            self.history.append({"role": "system", "content": self.system_prompt})

    def add_user_message(self, message: str) -> None:
        """Adds the initial network problem description or user input."""
        self.history.append({"role": "user", "content": message})

    def add_assistant_message(self, message: str) -> None:
        """Adds the LLM's response (e.g., Chain-of-Thought reasoning or a tool request)."""
        self.history.append({"role": "assistant", "content": message})

    def add_tool_observation(self, tool_name: str, result: str) -> None:
        """
        Adds the result of a tool execution (e.g., CLI output or simulation metric).
        We pass this back as a 'user' message so the LLM can read the environment's response.
        """
        observation = f"[Observation from tool '{tool_name}']: \n{result}"
        self.history.append({"role": "user", "content": observation})

    def get_full_history(self) -> List[Dict[str, str]]:
        """Returns the complete memory sequence for the LLM to process."""
        return self.history

    def get_recent_history(self, limit: int = 5) -> List[Dict[str, str]]:
        """
        Returns the system prompt plus the last `limit` messages.
        This is critical for preventing 'Context Window Overflow' if the agent uses
        dozens of tools for a single problem and the memory gets too long.
        """
        if not self.history:
            return []

        # Always keep the system prompt if it exists
        has_system_prompt = self.history[0]["role"] == "system"
        sys_prompt = [self.history[0]] if has_system_prompt else []

        # Get the most recent messages based on the limit
        recent_messages = self.history[-limit:]

        # If the system prompt is already inside our recent messages, avoid duplicating it
        if sys_prompt and recent_messages and sys_prompt[0] == recent_messages[0]:
            return recent_messages

        return sys_prompt + recent_messages


# --- Example Usage (You can delete this part later) ---
if __name__ == "__main__":
    # Test our memory module
    engineer_memory = AgentMemory(
        system_prompt="You are a senior Huawei IP network engineer."
    )

    engineer_memory.add_user_message("Problem: High latency on router R1.")
    engineer_memory.add_assistant_message(
        "I should check the interface status. Action: ping R2."
    )
    engineer_memory.add_tool_observation(
        "cli_simulator", "Reply from 192.168.1.2: bytes=32 time=500ms TTL=62"
    )

    print("Current memory trace:")
    for msg in engineer_memory.get_full_history():
        print(f"[{msg['role'].upper()}]: {msg['content']}")

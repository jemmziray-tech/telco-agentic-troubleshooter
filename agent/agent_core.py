import json
from typing import Dict, Any, Optional

# Import the pieces we already built!
from agent.memory import AgentMemory
from agent.reasoning import TELCO_SYSTEM_PROMPT, AgentReasoner
from tools.server_client import TelcoServerClient

class TelcoAgent:
    """
    The core orchestrator of the AI. Connects the LLM, Memory, and Tools
    into an autonomous ReAct (Reasoning + Acting) loop.
    """
    def __init__(self, llm_pipeline, server_client: TelcoServerClient):
        self.memory = AgentMemory(system_prompt=TELCO_SYSTEM_PROMPT)
        self.server_client = server_client
        self.llm_pipeline = llm_pipeline  # We will build this model loader later!
        self.max_steps = 10               # Stop after 10 tries to avoid infinite loops

    def _generate_llm_response(self) -> str:
        """
        Takes the recent memory and feeds it to the Cloud API to get the next step.
        """
        messages = self.memory.get_recent_history(limit=6)
        
        # Use our new custom formatter instead of the local tokenizer
        prompt = self.llm_pipeline.format_chat_prompt(messages)
        
        # Ask the cloud model to generate text
        response_text = self.llm_pipeline.generate(prompt)
        return response_text

    def solve_problem(self, problem_description: str) -> Optional[str]:
        """
        The main autonomous loop. Give it a problem, and it will try to solve it.
        """
        print(f"\n--- Starting Troubleshooting ---")
        print(f"Problem: {problem_description}")
        
        # 1. Reset memory for a fresh start and add the user's problem
        self.memory.reset()
        self.memory.add_user_message(problem_description)

        # 2. Start the ReAct Loop
        for step in range(self.max_steps):
            print(f"\n[Step {step + 1}/{self.max_steps}] Thinking...")
            
            # Get the model's output
            llm_text = self._generate_llm_response()
            self.memory.add_assistant_message(llm_text)
            
            # Parse the output to find Thoughts, Actions, and Answers
            parsed = AgentReasoner.parse_llm_output(llm_text)
            
            print(f"🧠 Thought: {parsed['thought']}")

            # 3. Check if we found the Final Answer!
            if parsed['final_answer']:
                print(f"✅ Final Answer Reached: {parsed['final_answer']}")
                return parsed['final_answer']

            # 4. If no final answer, check if the model wants to use a Tool
            if parsed['action']:
                tool_name = parsed['action']
                print(f"🛠️  Using Tool: {tool_name}")
                
                try:
                    # Safely load the JSON parameters for the tool
                    tool_params = json.loads(parsed['action_input']) if parsed['action_input'] else {}
                    
                    # Execute the tool via our server client
                    result = self.server_client.call_simulation_tool(tool_name, tool_params)
                    
                    # Tell the LLM what the tool returned
                    self.memory.add_tool_observation(tool_name, str(result))
                    print(f"👁️  Observation recorded.")
                    
                except json.JSONDecodeError:
                    error_msg = "Error: Invalid JSON format in Action Input."
                    self.memory.add_tool_observation(tool_name, error_msg)
                    print("⚠️  " + error_msg)
            else:
                # If the model didn't give an action or an answer, we force it to try again
                self.memory.add_user_message("Error: You must provide an Action or a Final Answer.")

        # If we hit max_steps without returning an answer
        print("❌ Failed to solve the problem within the step limit.")
        return None
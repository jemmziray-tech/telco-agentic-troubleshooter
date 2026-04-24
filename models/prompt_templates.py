import requests
from typing import List, Dict


class TelcoLLMPipeline:
    """
    Connects to our Google Colab GPU backend to generate text using Qwen.
    """

    def __init__(self, colab_api_url: str):
        # This is the ngrok link printed in your Colab notebook!
        self.api_url = colab_api_url
        print(f"Connected to Cloud GPU at {self.api_url}")

    def format_chat_prompt(self, messages: List[Dict[str, str]]) -> str:
        """
        Manually formats the memory into the Qwen ChatML format
        since we aren't using the local tokenizer anymore.
        """
        prompt = ""
        for msg in messages:
            prompt += f"<|im_start|>{msg['role']}\n{msg['content']}<|im_end|>\n"
        prompt += "<|im_start|>assistant\n"
        return prompt

    def generate(self, formatted_prompt: str) -> str:
        """
        Sends the prompt to Google Colab and waits for the AI's response.
        """
        try:
            response = requests.post(
                self.api_url,
                json={"prompt": formatted_prompt},
                timeout=120,  # Give the cloud GPU up to 2 minutes to think
            )
            response.raise_for_status()
            return response.json().get("response", "")
        except Exception as e:
            print(f"Failed to reach Colab Brain: {e}")
            return "Final Answer: Error reaching the cloud model."


# --- Example Usage ---
if __name__ == "__main__":
    # Paste the ngrok URL from your Colab output here
    COLAB_URL = "https://your-ngrok-link.ngrok-free.app/generate"

    pipeline = TelcoLLMPipeline(colab_api_url=COLAB_URL)
    prompt = pipeline.format_chat_prompt([{"role": "user", "content": "Say hello!"}])

    print("Asking the cloud...")
    print(pipeline.generate(prompt))

import pandas as pd
from models.prompt_templates import TelcoLLMPipeline
from tools.server_client import TelcoServerClient
from agent.agent_core import TelcoAgent

def main():
    print("🚀 Initializing Telco Troubleshooting Agent Pipeline...")

    # 1. Connect to the Cloud Brain (Google Colab)
    # TODO: Replace this with your actual ngrok link from Colab!
    COLAB_URL = "https://posture-unpadded-monotone.ngrok-free.dev/generate"
    try:
        llm_pipeline = TelcoLLMPipeline(colab_api_url=COLAB_URL)
    except Exception as e:
        print(f"❌ Failed to connect to Colab. Did you start the notebook? Error: {e}")
        return

    # 2. Connect to the Tool Server (The network simulation)
    # For now, we will point this to a local mock server we will build next
    TOOL_SERVER_URL = "http://localhost:8080" 
    AUTH_TOKEN = "zindi_practice_token"
    server_client = TelcoServerClient(base_url=TOOL_SERVER_URL, auth_token=AUTH_TOKEN)

    # 3. Initialize the Core Agent
    agent = TelcoAgent(llm_pipeline=llm_pipeline, server_client=server_client)

    # 4. Load the Dataset
    # Since we don't have the Zindi data downloaded yet, we will use mock data to test the magic!
    print("\n📂 Loading Network Problems...")
    mock_dataset = [
        {
            "problem_id": "TrackB_001", 
            "description": "User reports complete connectivity loss on Huawei Router R1. Check the routing table."
        },
        {
            "problem_id": "TrackA_001", 
            "description": "Base Station Alpha is showing high interference. Identify the faulty cell."
        }
    ]

    results = []

    # 5. The Magic Loop: Let the Agent solve the problems one by one
    for problem in mock_dataset:
        print(f"\n{'='*50}")
        print(f"🔍 Investigating Problem: {problem['problem_id']}")
        print(f"{'='*50}")
        
        # This calls the while-loop we built in agent_core.py!
        final_answer = agent.solve_problem(problem['description'])
        
        results.append({
            "problem_id": problem['problem_id'],
            "prediction": final_answer if final_answer else "Failed to solve"
        })

    # 6. Save the results to a CSV file for grading/showcase
    print("\n💾 Saving results to result.csv...")
    df = pd.DataFrame(results)
    df.to_csv("result.csv", index=False)
    print("✅ Run Complete! Check your result.csv file.")

if __name__ == "__main__":
    main()
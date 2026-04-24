from flask import Flask, request, jsonify

app = Flask(__name__)

# The exact fake token we put in your main.py
VALID_TOKEN = "Bearer zindi_practice_token"

def is_authorized(headers):
    """Checks if the AI agent sent the correct secret token."""
    auth_header = headers.get("Authorization")
    return auth_header == VALID_TOKEN

@app.route('/api/tools/<tool_name>/execute', methods=['POST'])
def execute_tool(tool_name):
    """
    This endpoint catches the tool requests from your Agent.
    """
    # 1. Security Check
    if not is_authorized(request.headers):
        print("❌ Unauthorized tool request blocked!")
        return jsonify({"error": "Unauthorized Access"}), 401

    # 2. Get the parameters the AI sent
    payload = request.json or {}

    # 3. Track B: The IP CLI Simulator
    if tool_name == "cli_simulator":
        command = payload.get("command", "").lower()
        print(f"\n🖥️ Server received CLI command: '{command}'")
        
        # Fake Huawei/Cisco router responses
        if "routing" in command or "route" in command:
            return jsonify({
                "output": "Destination/Mask    Proto   Pre  Cost      Flags NextHop         Interface\n"
                          "192.168.1.0/24      Direct  0    0           D   192.168.1.1     GigabitEthernet0/0/1\n"
                          "0.0.0.0/0           Static  60   0           D   10.0.0.1        GigabitEthernet0/0/2\n"
                          "[ERROR: Route flap detected on 10.0.0.1]"
            })
        elif "interface" in command:
            return jsonify({
                "output": "GigabitEthernet0/0/1 current state: UP\n"
                          "Line protocol current state: UP\n"
                          "Input bandwidth utilization  : 0.01%\n"
                          "Output bandwidth utilization : 99.9% [WARNING: Congestion]"
            })
        else:
            return jsonify({"output": "Unrecognized command or no issue found."})

    # 4. Track A: The Wireless Simulator
    elif tool_name == "wireless_sim":
        cell_id = payload.get("cell_id", "")
        print(f"\n📡 Server checking wireless cell: '{cell_id}'")
        
        # Fake wireless tower responses
        if cell_id == "Alpha" or cell_id == "C3":
            return jsonify({"status": "Critical", "issue": "High Interference Detected", "interference_level": "-65 dBm"})
        else:
            return jsonify({"status": "Normal", "issue": "None", "interference_level": "-105 dBm"})

    # Catch-all for tools that don't exist
    else:
        return jsonify({"error": f"Tool '{tool_name}' not found."}), 404

if __name__ == "__main__":
    # We need a quick extra package for this to run
    # pip install flask
    print("🟢 Starting Local Mock Agent Tool Server on port 8080...")
    print("Waiting for Agent requests...\n")
    app.run(port=8080, debug=False, use_reloader=False)
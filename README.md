# 📡 Telco-Agentic-Troubleshooter
> **An Advanced Distributed AI Agent Framework for Autonomous Telecommunication Network Diagnostics.**

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Conda](https://img.shields.io/badge/conda-environment-green.svg)
![LLM](https://img.shields.io/badge/LLM-Qwen--7B--Chat-orange.svg)
![Architecture](https://img.shields.io/badge/Architecture-Distributed--Cloud--Brain-red.svg)

---

## 🏗️ System Architecture

This project implements a sophisticated **ReAct (Reasoning and Acting)** loop designed to handle complex network troubleshooting. Due to the high compute requirements of Large Language Models (LLMs), the system utilizes a **Distributed Neural Architecture**:

1.  **The Local Client (Edge):** Manages the environment, state memory, and local network tool interfaces.
2.  **The Cloud Brain (Core):** A remote GPU-accelerated inference engine (hosted via Google Colab & ngrok) that handles the cognitive reasoning.
3.  **The Tool Layer:** A simulated Network Operations Center (NOC) environment capable of processing CLI and Wireless telemetry.



---

## 🚀 Key Features

* **Autonomous Reasoning:** Implements Chain-of-Thought (CoT) processing to decompose network failures into logical steps.
* **Persistent Context Memory:** A structured conversational buffer that tracks network observations across multiple troubleshooting steps.
* **Tool-Augmented Generation:** Integration with external APIs to simulate real-world interactions with Huawei, Cisco, and H3C network hardware.
* **Quantized Inference:** Optimized for efficiency using 4-bit NF4 quantization, allowing high-parameter models to run on accessible hardware.

---

## 🛠️ Project Structure

```text
├── agent/               # Cognitive Logic (Memory & Reasoning)
├── models/              # Cloud-GPU Interface & Prompt Engineering
├── tools/               # Network Simulation & API Mock Servers
├── evaluation/          # Performance & Accuracy Metrics
├── main.py              # Orchestration Entry Point
└── mock_server.py       # Simulated Telecom Environment
```

## 🔧 Installation & Setup

```text
1. Environment Configuration
```
```bash
conda create -n telco-agent python=3.10 -y
conda activate telco-agent
pip install -r requirements.txt
```

```text
2. Cloud Brain Initialization
```
```bash
Deploy the models/colab_backend.ipynb to Google Colab, enable T4 GPU, and establish the ngrok tunnel to generate the API endpoint.
```

```text
3. Local Execution
```
```bash
# Terminal 1: Start the Mock Network Environment
python tools/mock_server.py

# Terminal 2: Initialize the Troubleshooting Agent
python main.py
```


## 📈 Future Roadmap

```text
* Integration of RAG (Retrieval-Augmented Generation) for technical manual lookups.
* Support for Multi-Agent collaboration (Wireless Specialist + IP Specialist).
* Fine-tuning with LoRA on domain-specific telecom datasets.
```


## 👨‍💻 Developer Notes

```text
This framework is designed to be model-agnostic. While currently optimized for the Qwen architecture, the TelcoLLMPipeline can be scaled to 35B+ parameter models for production-grade network environments.
```
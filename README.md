# Local LLM Chatbot

A simple command-line chatbot built with **Python**, **Ollama**, and the **Qwen3:4B** Large Language Model.

This project is part of my AI Engineering learning journey, where I build AI applications from scratch while understanding the underlying architecture instead of only using frameworks.

---

## Features

- Local LLM using Ollama
- Qwen3:4B model
- Interactive command-line chatbot
- Conversation memory
- Graceful exit command
- Runs completely offline

---

## Tech Stack

- Python 3.x
- Ollama
- Qwen3:4B
- Git
- GitHub

---

## Project Architecture

```
User
  │
  ▼
Python Application
  │
  ▼
Conversation Memory
  │
  ▼
Ollama Python SDK
  │
  ▼
Ollama Runtime
  │
  ▼
Qwen3:4B
  │
  ▼
Response
```

---

## Project Structure

```
local-llm-chatbot/

├── app.py
├── config.py
├── README.md
├── requirements.txt
├── .gitignore
└── venv/
```

> More modules will be added as the project grows.

---

## Installation

### Clone the repository

```bash
git clone https://github.com/githubanooprode/local-llm-chatbot.git
cd local-llm-chatbot
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate

Windows PowerShell

```powershell
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama

Download and install Ollama from:

https://ollama.com

Pull the model

```bash
ollama pull qwen3:4b
```

---

## Run

```bash
python app.py
```

---

## Example

```
Enter your question:
Hello

Hello! How can I help you?

Enter your question:
My name is Anoop.

Nice to meet you, Anoop.

Enter your question:
What is my name?

Your name is Anoop.
```

---

## Version History

### v0.1.0

- Local chatbot
- Interactive loop
- Exit command

### v0.2.0

- Conversation memory
- Chat history support
- ChatGPT-style context handling

---

## Concepts Learned

- Python virtual environments
- Ollama Runtime
- Ollama Python SDK
- Chat API
- Conversation memory
- Context window
- Git
- GitHub
- Version control

---

## Roadmap

- [x] Local chatbot
- [x] Conversation memory
- [ ] Modular architecture
- [ ] System prompts
- [ ] Streaming responses
- [ ] Tool calling
- [ ] FastAPI backend
- [ ] React frontend
- [ ] RAG
- [ ] LangChain
- [ ] LangGraph
- [ ] ROS2 Integration
- [ ] Robotics AI Assistant

---

## Author

**Anoop Rode**

Hardware Engineer | AI & Robotics Enthusiast

GitHub:
https://github.com/githubanooprode

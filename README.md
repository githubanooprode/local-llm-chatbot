# Local LLM Chatbot

A simple command-line chatbot built with **Python**, **Ollama**, and the **Qwen3:4B** Large Language Model.

This project is part of my AI Engineering learning journey, where I build AI applications from scratch while understanding the underlying architecture instead of only using frameworks.

---

## Features

- Local LLM using Ollama
- Qwen3:4B model
- Interactive command-line chatbot
- Conversation memory
- Configurable system prompts
- Modular project architecture
- Centralized configuration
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
Python Application (app.py)
  │
  ▼
Conversation Manager
  │
  ▼
chatbot.py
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
Assistant Response
```

---

## Project Structure

```
local-llm-chatbot/

├── app.py
├── chatbot.py
├── config.py
├── README.md
├── requirements.txt
├── .gitignore
└── venv/
```

> The project architecture will continue to evolve as new AI engineering concepts are introduced.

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

### Activate the virtual environment

Windows PowerShell

```powershell
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama

Download and install Ollama:

https://ollama.com

Pull the Qwen model:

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

### v0.4.0

- Added configurable system prompts
- Introduced centralized configuration using `config.py`
- Chatbot personality can now be customized without modifying application logic
- Learned prompt engineering fundamentals

### v0.3.0

- Refactored project into modular architecture
- Introduced `chatbot.py`
- Separated application logic from LLM communication

### v0.2.0

- Added conversation memory
- Chat history support
- ChatGPT-style context handling

### v0.1.0

- Initial local LLM chatbot
- Interactive command-line interface
- Exit command

---

## Concepts Learned

- Python virtual environments
- Python modules
- Functions
- Configuration management
- Ollama Runtime
- Ollama Python SDK
- Chat API
- Conversation memory
- Context window
- System prompts
- Prompt engineering fundamentals
- Separation of concerns
- Git
- GitHub
- Version control

---

## Roadmap

- [x] Local chatbot
- [x] Conversation memory
- [x] Modular architecture
- [x] Configurable system prompts
- [ ] Streaming responses
- [ ] Persistent chat history
- [ ] Multiple chat sessions
- [ ] Tool calling
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] FastAPI backend
- [ ] React frontend
- [ ] LangChain
- [ ] LangGraph
- [ ] ROS2 integration
- [ ] Robotics AI Assistant

---

## Author

**Anoop Rode**

Hardware Engineer | AI & Robotics Enthusiast

GitHub:

https://github.com/githubanooprode

---

## License

This project is developed for educational and learning purposes as part of my AI Engineering journey.
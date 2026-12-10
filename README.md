# Local LLM Chatbot

A command-line AI chatbot built with **Python**, **Ollama**, and the **Qwen3:4B** Large Language Model.

This project is part of my AI Engineering learning journey, where I build AI applications from scratch while understanding the underlying architecture instead of relying solely on frameworks.

---

# Features

- Local LLM using Ollama
- Qwen3:4B model
- Interactive command-line chatbot
- Conversation memory
- Configurable system prompts
- Streaming responses
- Modular project architecture
- Centralized configuration
- Runs completely offline

---

# Tech Stack

- Python 3.x
- Ollama
- Qwen3:4B
- Git
- GitHub

---

# Project Architecture

```
                 User
                   │
                   ▼
               app.py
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
        Streaming Response
                   │
                   ▼
          Conversation Memory
```

---

# Project Structure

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

> The architecture will continue to evolve as new AI engineering concepts are introduced.

---

# Installation

## Clone the repository

```bash
git clone https://github.com/githubanooprode/local-llm-chatbot.git
cd local-llm-chatbot
```

## Create a virtual environment

```bash
python -m venv venv
```

## Activate the virtual environment

### Windows PowerShell

```powershell
venv\Scripts\activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Install Ollama

Download and install Ollama:

https://ollama.com

Pull the model:

```bash
ollama pull qwen3:4b
```

---

# Run

```bash
python app.py
```

---

# Example

```
Enter your question:
Hello

Hello! How can I help you today?

Enter your question:
My name is Anoop.

Nice to meet you, Anoop.

Enter your question:
What is my name?

Your name is Anoop.
```

---

# Version History

## v0.5.1

- Fixed conversation memory bug: each assistant answer is now stored on its own (the response buffer is reset every turn)
- `TEMPERATURE` from `config.py` is now passed to the model
- `MAX_HISTORY` now trims old messages so the context window never overflows
- Ignore empty input, accept `exit` or `quit`
- Renamed `requirement.txt` → `requirements.txt` and saved it as UTF-8 so `pip install -r` works

---

## v0.5.0

- Added real-time streaming responses
- Implemented Python generators (`yield`)
- Introduced Producer-Consumer architecture
- Preserved conversation memory while streaming
- Improved chatbot responsiveness

---

## v0.4.0

- Added configurable system prompts
- Introduced centralized configuration using `config.py`
- Learned prompt engineering fundamentals
- Chatbot personality can now be customized without modifying application logic

---

## v0.3.0

- Refactored project into modular architecture
- Introduced `chatbot.py`
- Separated application logic from LLM communication

---

## v0.2.0

- Added conversation memory
- Chat history support
- ChatGPT-style context handling

---

## v0.1.0

- Initial local LLM chatbot
- Interactive command-line interface
- Exit command

---

# Concepts Learned

## Python

- Virtual Environments
- Functions
- Modules
- Imports
- Lists
- Dictionaries
- Loops
- Configuration Management
- Python Generators (`yield`)
- Debugging state bugs in loops

## AI Engineering

- Ollama Runtime
- Ollama Python SDK
- Chat API
- Conversation Memory
- Context Window
- System Prompts
- Prompt Engineering
- Streaming Responses
- Producer-Consumer Pattern
- Context window management (history trimming)
- Sampling temperature

## Software Engineering

- Separation of Concerns
- Modular Architecture
- Git
- GitHub
- Version Control

---

# Roadmap

## Phase 1 — Foundations ✅

- [x] Local chatbot
- [x] Conversation memory
- [x] Modular architecture
- [x] Configurable system prompts

---

## Phase 2 — Better AI Applications 🚀

- [x] Streaming responses
- [ ] Persistent chat history
- [ ] Multiple chat sessions

---

## Phase 3 — AI Agent

- [ ] Tool Calling
- [ ] Calculator Tool
- [ ] File System Tool
- [ ] Web Search Tool

---

## Phase 4 — Advanced AI

- [ ] Retrieval-Augmented Generation (RAG)
- [ ] FastAPI Backend
- [ ] React Frontend
- [ ] LangChain
- [ ] LangGraph

---

## Phase 5 — Robotics AI Assistant 🤖

- [ ] ROS2 Integration
- [ ] Gazebo Simulation
- [ ] PX4 Integration
- [ ] Vision Models
- [ ] Robotics AI Assistant

---

# Lessons Learned

## v0.5.0

- Understood Python generators (`yield`)
- Learned how streaming APIs work
- Built a streaming chatbot
- Preserved conversation memory during streaming
- Understood the Producer-Consumer pattern

---

## v0.4.0

- Understood System, User and Assistant roles
- Learned Prompt Engineering fundamentals
- Centralized configuration using `config.py`

---

## v0.3.0

- Learned modular software architecture
- Separated responsibilities across files

---

## v0.2.0

- Learned how LLM conversation memory works

---

## v0.1.0

- Built my first local LLM chatbot

---

# Future Vision

The long-term goal of this project is to evolve from a simple command-line chatbot into a complete AI-powered Robotics Assistant capable of:

- Understanding natural language instructions
- Performing tool calling
- Integrating with ROS2
- Controlling simulated robots in Gazebo
- Operating real robotic hardware
- Serving as an intelligent robotics development assistant

---

# Author

**Anoop Rode**

Hardware Engineer | AI & Robotics Engineer

GitHub:

https://github.com/githubanooprode

---

# License

This project is developed for educational purposes as part of my AI Engineering learning journey.

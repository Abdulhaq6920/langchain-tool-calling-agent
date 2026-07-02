# 🤖 LangChain Tool Calling Agent

> A production-style AI Agent built with **LangChain v1**, **LangGraph**, **FastAPI**, and **Streamlit**, capable of autonomous tool calling, conversational memory, live weather retrieval, and web search.

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-v1-green?style=for-the-badge)
![LangGraph](https://img.shields.io/badge/LangGraph-Memory-orange?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge)

</p>

---

## 📖 Overview

This project demonstrates how to build a modern **AI Agent** using the latest LangChain architecture.

Instead of hardcoding business logic, the LLM autonomously decides when to use external tools such as a **Weather Tool** or a **Web Search Tool**, remembers previous conversations using **LangGraph Memory**, and responds through a clean **Streamlit** chat interface powered by a **FastAPI** backend.

The primary goal of this project is to showcase practical **Agentic AI** concepts rather than Retrieval-Augmented Generation (RAG).

---

# ✨ Features

* 🤖 AI Agent powered by LangChain v1
* 🧠 Conversational Memory using LangGraph
* 🌦 Live Weather Tool
* 🔍 Web Search Tool
* 🛠 Automatic Tool Selection
* 💬 ChatGPT-like Streamlit Interface
* ⚡ FastAPI Backend
* 🧩 Functional Programming Architecture
* 📄 REST API
* 🚀 Production-inspired Project Structure
* 📝 Logging
* ⚠ Graceful Error Handling
* 🔒 Environment Variable Configuration

---

# 🏗 Architecture

```text
                    Streamlit UI
                          │
                     HTTP Request
                          │
                          ▼
                    FastAPI Backend
                          │
                    LangChain Agent
                          │
          ┌───────────────┴───────────────┐
          │                               │
          ▼                               ▼
     Weather Tool                  Search Tool
          │                               │
          ▼                               ▼
      Weather API                    Web Search
                          │
                          ▼
                  LangGraph Memory
                          │
                          ▼
                     Final Response
```

---

# 📂 Project Structure

```text
langchain-tool-calling-agent/

│
├── backend/
│   ├── main.py
│   ├── agent.py
│   ├── config.py
│   ├── prompts.py
│   ├── logging_config.py
│   ├── models.py
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   └── chat.py
│   │
│   └── tools/
│       ├── __init__.py
│       ├── weather.py
│       └── search.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# ⚙ Tech Stack

| Category        | Technology   |
| --------------- | ------------ |
| Language        | Python       |
| Agent Framework | LangChain v1 |
| Memory          | LangGraph    |
| LLM             | Groq         |
| Backend         | FastAPI      |
| Frontend        | Streamlit    |
| HTTP Client     | Requests     |
| Search          | DDGS         |
| Weather         | wttr.in      |
| Validation      | Pydantic     |

---

# 🧠 Agent Workflow

```text
User Question
      │
      ▼
LangChain Agent
      │
      ▼
Needs Tool?
      │
 ┌────┴─────┐
 │          │
No         Yes
 │          │
 ▼          ▼
Answer   Execute Tool
             │
             ▼
      Tool Response
             │
             ▼
      Final Answer
             │
             ▼
 Conversation Memory
```

---

# 🛠 Available Tools

## 🌦 Weather Tool

Returns the current weather for a city.

Example

```text
What's the weather in Chennai?
```

---

## 🔍 Search Tool

Searches the web for recent information.

Example

```text
Latest NVIDIA news
```

---

# 🧠 Memory

The project uses **LangGraph MemorySaver** to maintain conversation history.

Example

```text
You:
My name is Abdul.

Assistant:
Nice to meet you, Abdul!

-------------------------

You:
What is my name?

Assistant:
Your name is Abdul.
```

---

# 🚀 Getting Started

## 1. Clone Repository

```bash
git clone https://github.com/<your-username>/langchain-tool-calling-agent.git

cd langchain-tool-calling-agent
```

---

## 2. Create Virtual Environment

```bash
python -m venv .venv
```

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_api_key

MODEL_NAME=llama-3.3-70b-versatile
```

---

## 5. Start FastAPI

```bash
uvicorn backend.main:app --reload
```

Backend

```
http://127.0.0.1:8000
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## 6. Start Streamlit

```bash
streamlit run frontend/app.py
```

---

# 💬 Example Conversation

### Greeting

```
You:
Hi

Assistant:
Hello! How can I help you today?
```

---

### Weather

```
You:
What's the weather in Chennai?

Assistant:
Current weather in Chennai

🌤 Condition: Partly Cloudy
🌡 Temperature: 31°C
💧 Humidity: 76%
💨 Wind Speed: 14 km/h
```

---

### Search

```
You:
Latest NVIDIA news

Assistant:
Here are today's major NVIDIA updates...
```

---

### Memory

```
You:
Remember that I'm preparing for GenAI interviews.

Assistant:
Sure! I'll keep that in mind during this conversation.

You:
What am I preparing for?

Assistant:
You're preparing for GenAI interviews.
```

---

# 📸 Screenshots

Add screenshots here.

```
assets/home.png

assets/weather.png

assets/search.png
```

---

# 🎯 Learning Outcomes

This project demonstrates:

* LangChain Agent Development
* AI Tool Calling
* LangGraph Memory
* FastAPI REST APIs
* Streamlit Frontend
* Prompt Engineering
* Functional Programming
* REST API Integration
* Error Handling
* Clean Project Structure

---

# 🔮 Future Improvements

* Streaming Responses
* Multiple AI Tools
* Calculator Tool
* Currency Converter
* News Tool
* Docker Support
* Authentication
* Chat History Database
* Multi-Agent Architecture

---

# 🤝 Contributing

Contributions, suggestions, and improvements are always welcome.

Feel free to fork the repository and submit a pull request.

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Abdul Haq**

If you found this project helpful, consider giving it a ⭐ on GitHub.

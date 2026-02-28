# 🤖 SaaS Procurement Agent

![Python version](https://img.shields.io/badge/python-3.11%2B-blue)
![Langchain](https://img.shields.io/badge/Langchain-Core-green)
![Playwright](https://img.shields.io/badge/Playwright-Automated-purple)

> State-of-the-art AI-powered browser automation agent designed to navigate, extract, and process complex web data autonomously without manual intervention.

---

## 📖 Overview

The **SaaS Procurement Agent** is an intelligent web scraping and automation tool powered by Large Language Models (LLMs) and `browser-use`. It seamlessly navigates through web portals, understands the DOM context, executes complex multi-step workflows, and extracts structured data—currently demonstrated by gathering trending SaaS items into a structured CSV format.

This agent replaces brittle, hard-coded web scraping scripts with adaptive AI that can read, reason, and interact with web pages just like a human user.

### ✨ Key Features

- **🧠 LLM-Driven Navigation**: Uses state-of-the-art models (Google Gemini 3.0 Flash Preview as primary, OpenAI GPT-4o as fallback) to understand page structure and determine the next best action.
- **🛡️ Resilient Execution**: Adapts to UI changes automatically—no more broken scripts due to minor CSS or XPath changes.
- **📊 Structured Output Generation**: Guarantees output matches a predefined Pydantic schema (`TrendersList`) before saving to `.csv`.
- **🔄 Fallback Mechanisms**: Built-in redundancy shifts from Google Gemini to OpenAI if rate limits or API issues occur.
- **🕵️ Headless & Secure Operations**: Leverages Playwright with persistent contexts and custom security flags to bypass complex enterprise portal restrictions.

---

## 🏗️ Architecture Stack

* **Language**: Python 3.11+
* **Core Agent Framework**: `browser-use`
* **LLM Orchestration**: `langchain-google-genai`, `langchain-openai`
* **Browser Automation**: `playwright`
* **Data Validation**: `pydantic`
* **Environment Management**: `python-dotenv`, `uv` (optional)

---

## 📂 Project Structure

```text
BUAgents/
├── Dcos/                                  # Documentation and Design docs
├── venv/                                  # (Gitignored) Virtual Environment
├── .env                                   # (Gitignored) API Keys and Config
├── README.md                              # Project Documentation (You are here!)
├── RUN_AGENT.md                           # Quickstart running guide
├── main.py                                # Entry point logic (if applicable)
├── procurement_agent.py                   # 🧠 Core Agent Implementation
├── procurement_agent_requirements.txt     # Pip dependency list
├── pyproject.toml                         # Modern Python project configuration
├── test_browser.py                        # Browser/Playwright test utilities
└── test_sync.py                           # Async/Sync test utilities
```

---

## 🚀 Getting Started

### Prerequisites

Ensure you have the following installed on your machine:
- **Python 3.11 or higher**
- Git

### 1. Clone & Setup Environment

It is highly recommended to use an isolated virtual environment.

```powershell
# Create an isolated python virtual environment
python -m venv venv

# Activate it (Windows)
.\venv\Scripts\activate

# Or on Mac/Linux:
# source venv/bin/activate
```

### 2. Install Dependencies

Install the required Python packages and Playwright browsers:

```powershell
pip install -r procurement_agent_requirements.txt
# Ensure the Playwright browsers are installed:
playwright install
```

### 3. Configuration (`.env`)

Create a `.env` file in the root directory (`BUAgents/.env`) and configure your API keys. The agent uses Gemini as the primary engine and falls back to OpenAI.

```ini
# Add your API Keys
GEMINI_API_KEY="your_google_gemini_api_key_here"
OPENAI_API_KEY="your_openai_api_key_here"

# (Optional) Target Portal URL
PORTAL_URL="https://example-procurement-portal.com"
```

---

## 💻 Usage

Run the primary agent script:

```powershell
python procurement_agent.py
```

### What happens when you run this?
1. The script initializes logging (both console and `procurement_agent.log`).
2. A headless persistent browser context is launched.
3. The LLM evaluates the target page, interprets the generic prompt to find "Trending" items, and navigates.
4. Structured data is extracted using the `TrenderItem` Pydantic model.
5. Upon successful extraction, data is serialized and saved to `latest_trenders.csv` in the root directory.

---

## 🛠️ Advanced Details

### Logging and Debugging
All actions, LLM reasoning thoughts, and system state transitions are outputted to `procurement_agent.log`. If the agent fails to find elements or parse data, check this file to understand the AI's "thought process."

### Modifying the Agent Task
To change what the agent does, edit the `task_prompt` inside `procurement_agent.py`:
```python
task_prompt = f"""
    You are an automated web scraping agent.
    1. Go to the home page of {PORTAL_URL}.
    # ... update steps here ...
"""
```

---
*Built with ❤️ utilizing Agentic AI frameworks.*

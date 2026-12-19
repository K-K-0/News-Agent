# 📰 Autonomous Newsletter Agent

An autonomous AI agent built with **LangGraph** and **LangChain** that researches the latest AI agent news, summarizes the most relevant articles, generates a professional newsletter, reviews its own work, and simulates sending the newsletter.

## Features

- 🔍 Researches the latest AI agent news using Tavily Search
- 🤖 Uses an LLM (Groq Llama 3.3) to summarize articles
- ✍️ Generates a clean Markdown newsletter
- 🧐 Performs self-review and improves the newsletter automatically
- 👤 Supports Human-in-the-Loop mode
- 📄 Saves the generated newsletter as a Markdown file
- 📥 Download newsletter directly from the Streamlit UI
- ⚡ Built using LangGraph for multi-step autonomous execution

---


# Agent Workflow

```text
User Goal
    │
    ▼
Planner
    │
    ▼
Research (Tavily Search)
    │
    ▼
Summarize Articles
    │
    ▼
Generate Newsletter
    │
    ▼
Review Newsletter
    │
    ├──────────────┐
    │ Score < 5    │
    ▼              │
Improve            │
    │              │
    └──────────────┘
    │
    ▼
Human Approval (Optional)
    │
    ▼
Save Newsletter
    │
    ▼
Simulate Email
```

---

# Prerequisites

- Python 3.10 or higher
- Groq API Key
- Tavily API Key

---

# Installation

## 1. Clone the Repository

```bash
git clone <repository-url>

cd newsletter-agent
```

---

## 2. Create a Virtual Environment

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

### Windows

```cmd
python -m venv venv

venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key
```

---

# Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

# Run from Terminal

To execute the agent without the Streamlit UI:

```bash
python main.py
```

---

# Using the Application

1. Enter the newsletter goal.
2. Select the execution mode:
   - **Fully Autonomous**
   - **Human-in-the-Loop**
3. Click **Run Agent**.
4. Wait for the agent to complete all steps.
5. Preview the generated newsletter.
6. Download the generated Markdown (`newsletter.md`).

---

# Technologies Used

- Python
- LangGraph
- LangChain
- Groq (Llama 3.3)
- Tavily Search API
- Streamlit
- Markdown

---

# Assignment Requirements Covered

| Requirement | Status |
|------------|--------|
| Goal Input | ✅ |
| Research Latest AI News | ✅ |
| Summarize Top Articles | ✅ |
| Generate Newsletter | ✅ |
| Markdown Output | ✅ |
| Simulated Email | ✅ |
| Multi-Step Reasoning | ✅ |
| Tool Usage | ✅ |
| Self Reflection | ✅ |
| Human-in-the-Loop Mode | ✅ |
| Streamlit Frontend | ✅ |

---

# Future Improvements

- Real email delivery using SMTP or Gmail API
- Scheduled weekly newsletter generation
- Better article ranking using embeddings
- Support for multiple newsletter topics
- Export to PDF
- Persistent newsletter history
- Multi-user authentication
- Docker deployment
- Cloud deployment (Render / Cloud Run / Railway)

---

# Author

**Aditya Yadav**

Built as an AI Developer assignment demonstrating autonomous agent workflows using LangGraph.
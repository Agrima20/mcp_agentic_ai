# 🤖 MCP Agentic AI System

> A production-grade AI agent that actually calls tools. Not pretends to.

Built with Model Context Protocol, LangGraph ReAct loop, and Groq inference.
Connected to real APIs. Engineered to eliminate tool-call hallucinations.

---

## ⚡ What it does

Type a query. The agent reasons, picks the right tool, calls it,
gets real data back, and answers. No hardcoded routing. No hallucinations.

---

## 🏗️ Architecture

User Query
↓
Streamlit UI
↓
ReAct Agent (Qwen3-32B on Groq)
↓
FastMCP Server (stdio transport)
↓
Tools: Weather API · DuckDuckGo · Calculator

---

## 🛠️ Stack

| Layer       | Technology            |
| ----------- | --------------------- |
| Agent       | LangChain + LangGraph |
| LLM         | Qwen3-32B via Groq    |
| Tool Server | FastMCP over stdio    |
| UI          | Streamlit             |
| Search      | DuckDuckGo            |
| Weather     | WeatherAPI            |

---

## 🔧 Tools Connected

- 🌤️ **Weather** — real-time city weather via WeatherAPI
- 🔍 **Search** — live web search via DuckDuckGo
- 🧮 **Calculator** — safe expression evaluator + individual math ops

---

## 🚀 Run Locally

1. Clone the repo
2. Install dependencies
   pip install -r requirements.txt
3. Add your API keys to .env
   GROQ_API_KEY=your_key
   WEATHER_API_KEY=your_key
4. Run
   streamlit run app.py

---

## 💡 Key Engineering Decisions

- **stdio transport** — no HTTP overhead for local deployment
- **Temperature=0** — deterministic, reliable tool calling
- **Strict prompt engineering** — model must invoke actual tools,
  never write function calls as text
- **Safe eval** — calculator strips all builtins, only whitelists
  math functions. No code injection possible.

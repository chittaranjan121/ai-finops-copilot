# 🤖 AI FinOps Copilot

An AI-powered assistant to analyze Snowflake usage, generate SQL, and provide insights using natural language.

---

## 🚀 Features

- 🔍 Ask questions in plain English
- 🧠 AI generates Snowflake SQL (Cortex)
- 📊 Executes queries & returns results
- 🛡 Guardrails (blocks unsafe SQL)
- 🔁 Auto-retry & query fixing
- 📈 Evaluation layer (score + confidence)
- 💬 Explanation of results
- 🧠 Memory (conversation tracking)

---

## 🏗 Architecture

User → Streamlit UI → FastAPI → LangGraph Agent → Snowflake Cortex → Results

---

## ⚙️ Tech Stack

- Python
- Streamlit (UI)
- FastAPI (Backend)
- LangGraph (AI agent)
- Snowflake Cortex
- Docker
- AWS EC2

---

## 🖥 Demo

![UI Screenshot](screenshots/ui.png)

![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)

![alt text](image-3.png)

---

## 🧪 Example Queries

- Top users by query count
- Warehouse credit usage
- Failed queries analysis
- Cost optimization insights

---

## ▶️ Run Locally

```bash
git clone <repo>
cd ai-finops-copilot

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
python -m app.main


Run with Docker

docker build -t ai-finops .
docker run -p 8000:8000 ai-finops


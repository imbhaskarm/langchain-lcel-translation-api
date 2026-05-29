# LangChain LCEL Translation API

Two ways to use a translation chain built with LangChain Expression Language (LCEL) and Groq:

1. `translate.py` — run from the terminal, translates a sentence to French
2. `server.py` — exposes the same chain as a REST API using LangServe and FastAPI

Built while learning how LCEL's pipe operator (`|`) chains prompts, models, and parsers together — and how LangServe turns any chain into a REST endpoint with minimal code.

---

## Setup

```bash
git clone https://github.com/imbhaskarm/langchain-lcel-translation-api.git
cd langchain-lcel-translation-api
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
```

Add your Groq API key to `.env`. Get a free key at https://console.groq.com

---

## Run

**CLI — translate a sentence:**
```bash
python translate.py
# Output: Bonjour, comment allez-vous ?
```

**API server:**
```bash
python server.py
```

Then open http://127.0.0.1:8000/chain/playground to test interactively in your browser.

Or call it with curl:
```bash
curl -X POST http://127.0.0.1:8000/chain/invoke \
  -H "Content-Type: application/json" \
  -d '{"input": {"language": "Spanish", "text": "Good morning"}}'
```

---

## Project Structure

```
langchain-lcel-translation-api/
├── translate.py       # CLI entry point — runs the chain directly
├── server.py          # FastAPI + LangServe entry point
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## What I Learned

- LCEL's `prompt | model | parser` replaces verbose chain class constructors
- `StrOutputParser` extracts the `.content` string from the LLM response object automatically
- LangServe's `add_routes()` creates `/invoke`, `/batch`, `/stream`, and `/playground` routes for any chain in one line
- The same chain object works both as a CLI tool and as a server endpoint — no duplication

---

## Tech Stack

| Tool | Purpose |
|---|---|
| LangChain (LCEL) | Chain composition with the pipe operator |
| Groq (Llama 3) | LLM inference |
| LangServe | REST API wrapper for LangChain chains |
| FastAPI + Uvicorn | Web server |

---

## GitHub Topics

`langchain` `lcel` `langserve` `groq` `fastapi`

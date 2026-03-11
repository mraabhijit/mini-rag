# Mini-RAG Telegram Bot

> A lightweight, fully local Telegram bot powered by RAG (Retrieval-Augmented Generation) and Ollama — ask questions against your own knowledge base, no cloud APIs required.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/LLM-Ollama-black?logo=ollama)
![License](https://img.shields.io/badge/license-MIT-green)

---

## Features

- **Telegram Bot Interface** — command-driven Q&A directly inside Telegram
- **Mini-RAG Pipeline** — embed → retrieve → generate, end-to-end
- **Local LLM via Ollama** — fully offline, no OpenAI/Gemini API needed
- **SQLite Vector Store** — lightweight cosine-similarity search, no external DB required
- **LRU Response Cache** — avoids redundant LLM calls for repeated queries
- **Modular Architecture** — `bot/`, `rag/`, `llm/` packages are independently testable

---

## Commands

| Command | Description |
|---|---|
| `/start` | Welcome message and introduction |
| `/help` | Show usage instructions |
| `/ask <query>` | Ask a question using the RAG system |
| `/summarize` | Summarize recent conversation history |
| `/stats` | Display knowledge base statistics |

---

## Architecture

```
mini-rag/
├── bot/
│   ├── bot.py              # Bot setup and lifecycle
│   └── handlers.py         # Command handlers (/ask, /help, /stats …)
├── rag/
│   ├── embeddings.py       # sentence-transformers wrapper
│   ├── vector_store.py     # SQLite vector DB (cosine similarity)
│   └── retriever.py        # End-to-end RAG pipeline
├── llm/
│   └── ollama_client.py    # Ollama API client
├── knowledge/              # Drop .md / .txt files here
├── config.py               # Central configuration (env-driven)
├── init_knowledge_base.py  # One-off KB initialisation script
└── main.py                 # Application entry point
```

### Data Flow

```
User → Telegram
         │
         └─► bot/handlers.py (ask_command)
                   │
                   └─► rag/retriever.py (answer_query)
                             │
                             ├─► rag/embeddings.py   ← encode query
                             ├─► rag/vector_store.py ← top-k cosine search
                             └─► llm/ollama_client.py ← generate answer
                                       │
                                       └──────────────────► Response → User
```

---

## Setup

### Prerequisites

1. **Python 3.9+**
2. **Ollama** — [ollama.ai](https://ollama.ai)
3. **Telegram Bot Token** — create one via [@BotFather](https://t.me/botfather)

### Installation

1. **Clone the repo:**
   ```bash
   git clone https://github.com/<your-username>/mini-rag.git
   cd mini-rag
   ```

2. **Install dependencies** (pick one):
   ```bash
   # Recommended — uses uv lockfile
   uv sync

   # Alternative
   pip install -r requirements.txt
   ```

3. **Pull an Ollama model:**
   ```bash
   ollama pull llama3.2:1b
   ```
   Other supported models: `llama3.2:3b`, `mistral:7b`, `phi3:mini`

4. **Start the Ollama server** (keep this running in a separate terminal):
   ```bash
   ollama serve
   ```

5. **Configure environment variables:**
   ```bash
   copy .env.example .env   # Windows
   cp  .env.example .env    # macOS / Linux
   ```
   Then edit `.env` and fill in your values (see table below).

6. **Initialise the knowledge base** (separate terminal from Ollama):
   ```bash
   uv run python init_knowledge_base.py
   ```

7. **Run the bot:**
   ```bash
   uv run python main.py
   ```

---

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `TELEGRAM_BOT_TOKEN` | *(required)* | Token from @BotFather |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server URL |
| `OLLAMA_MODEL` | `llama3.2:1b` | Model to use for generation |
| `LLM_TEMPERATURE` | `0.7` | Sampling temperature |
| `LLM_MAX_TOKENS` | `512` | Max tokens per response |
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | Sentence-transformers model |
| `CHUNK_SIZE` | `500` | Characters per knowledge chunk |
| `CHUNK_OVERLAP` | `50` | Overlap between chunks |
| `TOP_K_RETRIEVAL` | `3` | Number of chunks retrieved per query |
| `ENABLE_CACHE` | `true` | Enable LRU response caching |
| `CACHE_SIZE` | `100` | Max cached responses |
| `MAX_CONVERSATION_HISTORY` | `10` | Turns kept in memory for `/summarize` |

---

## Models Used

| Component | Model | Notes |
|---|---|---|
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` | 384-dim, ~100 MB download |
| LLM | Ollama `llama3.2:1b` | Configurable via `OLLAMA_MODEL` |
| Vector Store | SQLite (custom cosine similarity) | No extra server needed |

---

## Adding Knowledge

1. Drop `.md` or `.txt` files into the `knowledge/` directory.
2. Re-run initialisation:
   ```bash
   uv run python init_knowledge_base.py
   ```
3. Restart the bot.

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| `Ollama service is not available` | Run `ollama serve` in a separate terminal |
| `Model not found` | Run `ollama pull llama3.2:1b` |
| `TELEGRAM_BOT_TOKEN is required` | Ensure `.env` exists with a valid token |
| Bot doesn't respond | Verify bot is running and token is correct |
| Slow responses | Use `phi3:mini`, or lower `TOP_K_RETRIEVAL` / `LLM_MAX_TOKENS` |

---

## Project Docs

- [QUICKSTART.md](QUICKSTART.md) — step-by-step first-time setup
- [ARCHITECTURE.md](ARCHITECTURE.md) — deep-dive into modules, data flows, and design patterns

---

## License

[MIT](LICENSE)

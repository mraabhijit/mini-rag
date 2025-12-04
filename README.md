# Mini-RAG Telegram Bot

A lightweight Telegram bot with RAG (Retrieval-Augmented Generation) capabilities powered by local LLMs.

## Features

- **Telegram Bot Interface** with command support (synchronous, simple implementation)
- **Mini-RAG System** using local embeddings and vector search
- **Local LLM Integration** via Ollama
- **SQLite Vector Database** for efficient retrieval
- **Modular Architecture** for easy maintenance

## Commands

- `/start` - Welcome message and bot introduction
- `/help` - Show usage instructions
- `/ask <query>` - Ask questions using RAG system
- `/summarize` - Summarize recent conversation

## Architecture

```
mini-rag/
├── bot/
│   ├── __init__.py
│   ├── handlers.py          # Telegram command handlers
│   └── bot.py              # Bot initialization
├── rag/
│   ├── __init__.py
│   ├── embeddings.py       # Embedding generation
│   ├── vector_store.py     # SQLite vector database
│   └── retriever.py        # RAG retrieval logic
├── llm/
│   ├── __init__.py
│   └── ollama_client.py    # Ollama LLM interface
├── knowledge/
│   └── *.md                # Knowledge base documents
├── config.py               # Configuration settings
├── main.py                 # Application entry point
└── requirements.txt        # Python dependencies
```

## Setup

### Prerequisites

1. **Python 3.9+**
2. **Ollama** - Install from [ollama.ai](https://ollama.ai)
3. **Telegram Bot Token** - Get from [@BotFather](https://t.me/botfather)

### Installation

1. **Clone and navigate to the project:**
   ```bash
   cd <path to directory>\mini-rag
   ```

2. **Install dependencies:**
   ```bash
   conda create -n mini-rag python=3.9
   conda activate mini-rag
   pip install -r requirements.txt
   ```
   or 

   ```bash
   uv sync
   ```

3. **Pull Ollama model:**
   ```bash
   ollama pull llama3.2:1b
   ```

4. **Start Ollama server:**
   ```bash
   ollama run llama3.2:1b
   ```

4. **Set up environment variables:**
   Create a copy of `.example.env` to `.env` file:
   ```env
   TELEGRAM_BOT_TOKEN=your_bot_token_here
   OLLAMA_MODEL=llama3.2:1b
   EMBEDDING_MODEL=all-MiniLM-L6-v2
   ```

5. **Initialize the knowledge base:**
   In a different terminal/command prompt to ollama
   ```bash
   uv run python init_knowledge_base.py
   ```

6. **Run the bot:**
   ```bash
   uv run python main.py
   ```

## Models Used

- **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2` (384 dimensions)
- **LLM**: Ollama with `llama3.2:1b` (configurable)
- **Vector Store**: SQLite with vector extension

## System Design

```
User → Telegram → Bot Handler → RAG Retriever → Vector Store
                                      ↓
                                  LLM (Ollama)
                                      ↓
                                  Response → User
```

1. User sends query via Telegram
2. Bot processes command and extracts query
3. RAG system:
   - Embeds query using sentence-transformers
   - Retrieves top-k relevant chunks from SQLite
   - Builds context with retrieved documents
4. LLM generates response using context
5. Bot sends response back to user

## Configuration

Edit `config.py` to customize:
- Chunk size and overlap
- Top-k retrieval count
- LLM temperature and max tokens
- Cache settings

## Adding Knowledge

Add `.md` or `.txt` files to the `knowledge/` directory and re-run initialization:

```bash
python -m rag.vector_store --init
```

## Troubleshooting

- **Ollama not running**: Start Ollama service
- **Bot not responding**: Check bot token in `.env`
- **Slow responses**: Use smaller LLM model (e.g., `phi3:mini`)

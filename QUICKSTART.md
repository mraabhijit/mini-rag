# Quick Start Guide

## Prerequisites

Before you begin, ensure you have:

1. **Python 3.9 or higher** installed
2. **Ollama** installed and running ([Download here](https://ollama.ai))
3. **Telegram account** and bot token from [@BotFather](https://t.me/botfather)

## Step 1: Get Your Telegram Bot Token

1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Follow the prompts to create your bot
4. Copy the bot token (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

## Step 2: Install Ollama Model

Open a terminal and run:

```bash
ollama pull llama3.2:1b
```

This downloads a small, fast model (~1GB). You can use other models like:
- `llama3.2:3b` - Better quality, larger size
- `mistral:7b` - High quality, requires more RAM
- `phi3:mini` - Very small and fast

## Step 3: Set Up the Project

### Install Dependencies

```bash
cd <path>\mini-rag
uv sync
```

### Configure Environment

Create a `.env` file (copy from `.env.example`):

```bash
copy .env.example .env
```

Edit `.env` and add your bot token:

```env
TELEGRAM_BOT_TOKEN=your_actual_bot_token_here
```

## Step 4: Initialize Knowledge Base

Run the initialization script:

```bash
python init_knowledge_base.py
```

This will:
- Load the embedding model (~100MB download first time)
- Process all documents in the `knowledge/` folder
- Create embeddings and store them in SQLite

**Expected output:**
```
Knowledge Base Initialization
Found 3 documents:
   - machine_learning.md
   - rag_explained.md
   - python_guide.md
...
Knowledge Base Initialized Successfully!
Total Documents: 3
Total Chunks: 45
```

## Step 5: Run the Bot

Start the bot:

```bash
python main.py
```

**Expected output:**
```
Mini-RAG Telegram Bot
Configuration valid
Ollama service is running
Model 'llama3.2:1b' is available
Knowledge base already initialized (3 docs, 45 chunks)
Starting Telegram bot...
```

## Step 6: Test Your Bot

1. Open Telegram
2. Search for your bot by username
3. Send `/start` to begin
4. Try these commands:
   - `/ask What is machine learning?`
   - `/ask How does RAG work?`
   - `/ask Explain Python decorators`
   - `/stats` - View knowledge base stats
   - `/summarize` - Summarize conversation

## Troubleshooting

### "Ollama service is not available"

**Solution:** Make sure Ollama is running:
- Windows: Check system tray for Ollama icon
- macOS/Linux: Run `ollama serve` in a terminal

### "Model not found"

**Solution:** Pull the model:
```bash
ollama pull llama3.2:1b
```

### "TELEGRAM_BOT_TOKEN is required"

**Solution:** Make sure you created `.env` file and added your token

### Bot doesn't respond

**Solution:** 
1. Check if bot is running (terminal should show "Starting Telegram bot...")
2. Verify bot token is correct
3. Make sure you started a chat with the bot in Telegram

### Slow responses

**Solution:**
- Use a smaller model: `phi3:mini`
- Reduce `TOP_K_RETRIEVAL` in `.env` (try 2 instead of 3)
- Reduce `LLM_MAX_TOKENS` (try 256 instead of 512)

## Adding Your Own Knowledge

1. Create `.md` or `.txt` files in the `knowledge/` folder
2. Run `python init_knowledge_base.py` again
3. Restart the bot

**Example:**

Create `knowledge/company_policy.md`:
```markdown
# Company Policies

## Working Hours
Our standard working hours are 9 AM to 5 PM...

## Leave Policy
Employees are entitled to 20 days of paid leave...
```

Then reinitialize:
```bash
python init_knowledge_base.py
python main.py
```

## Customization

### Change the LLM Model

Edit `.env`:
```env
OLLAMA_MODEL=mistral:7b
```

Then pull the model:
```bash
ollama pull mistral:7b
```

### Adjust Chunk Size

Edit `.env`:
```env
CHUNK_SIZE=300
CHUNK_OVERLAP=30
```

Smaller chunks = more precise but may lose context
Larger chunks = more context but less precise

### Change Retrieval Count

Edit `.env`:
```env
TOP_K_RETRIEVAL=5
```

More chunks = more context but slower responses

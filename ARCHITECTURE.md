# Project Structure

## Directory Layout

```
mini-rag/
├── bot/                        # Telegram bot module
│   ├── __init__.py            # Package initializer
│   ├── bot.py                 # Bot setup and lifecycle
│   └── handlers.py            # Command handlers
│
├── llm/                        # LLM integration module
│   ├── __init__.py            # Package initializer
│   └── ollama_client.py       # Ollama client wrapper
│
├── rag/                        # RAG system module
│   ├── __init__.py            # Package initializer
│   ├── embeddings.py          # Embedding model wrapper
│   ├── retriever.py           # RAG retrieval logic
│   └── vector_store.py        # SQLite vector database
│
├── knowledge/                  # Knowledge base documents
│   ├── machine_learning.md    # ML concepts and algorithms
│   ├── python_guide.md        # Python programming guide
│   └── rag_explained.md       # RAG system explanation
│
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
├── config.py                  # Central configuration
├── init_knowledge_base.py     # KB initialization script
├── main.py                    # Application entry point
├── QUICKSTART.md              # Quick start guide
├── README.md                  # Project documentation
└── requirements.txt           # Python dependencies
```

## Module Descriptions

### `bot/` - Telegram Bot Interface

**bot.py**
- `TelegramBot` class: Main bot wrapper
- `create_bot()`: Factory function for bot creation
- Handles bot lifecycle (setup, run, stop)

**handlers.py**
- `start_command()`: Welcome message
- `help_command()`: Usage instructions
- `ask_command()`: RAG-powered Q&A
- `summarize_command()`: Conversation summarization
- `stats_command()`: Knowledge base statistics
- `handle_message()`: Process regular messages
- `error_handler()`: Global error handling

### `llm/` - Language Model Integration

**ollama_client.py**
- `OllamaClient` class: Ollama API wrapper
- `generate()`: Text generation with context
- `is_available()`: Service health check
- `check_model()`: Model availability check
- `get_ollama_client()`: Singleton instance getter

### `rag/` - Retrieval-Augmented Generation

**embeddings.py**
- `EmbeddingModel` class: Sentence-transformers wrapper
- `encode()`: Batch text encoding
- `encode_query()`: Single query encoding
- `get_embedding_model()`: Singleton instance getter

**vector_store.py**
- `VectorStore` class: SQLite vector database
- `add_document()`: Store document with embeddings
- `search()`: Cosine similarity search
- `chunk_text()`: Text chunking utility
- `get_vector_store()`: Singleton instance getter

**retriever.py**
- `RAGRetriever` class: End-to-end RAG pipeline
- `retrieve()`: Get relevant chunks for query
- `answer_query()`: Generate answer with context
- `get_rag_retriever()`: Singleton instance getter

### Configuration Files

**config.py**
- Environment variable loading
- Path configuration
- Model settings
- RAG parameters
- System prompts

**.env**
- Telegram bot token
- Ollama configuration
- Model selection
- Performance tuning

## Data Flow

### 1. Initialization Flow

```
main.py
  ├─> Check prerequisites
  │   ├─> Validate config
  │   ├─> Check Ollama service
  │   └─> Verify model availability
  │
  ├─> Initialize knowledge base
  │   ├─> Load documents from knowledge/
  │   ├─> Chunk text
  │   ├─> Generate embeddings
  │   └─> Store in SQLite
  │
  └─> Start bot
      ├─> Register handlers
      └─> Begin polling
```

### 2. Query Processing Flow

```
User sends message
  │
  ├─> Telegram API
  │
  ├─> bot/handlers.py (ask_command)
  │
  ├─> rag/retriever.py (answer_query)
  │   │
  │   ├─> rag/embeddings.py (encode_query)
  │   │
  │   ├─> rag/vector_store.py (search)
  │   │   └─> Cosine similarity matching
  │   │
  │   ├─> Build context from top-k chunks
  │   │
  │   └─> llm/ollama_client.py (generate)
  │       └─> Ollama API call
  │
  └─> Response sent to user
```

### 3. Knowledge Base Update Flow

```
init_knowledge_base.py
  │
  ├─> Read documents from knowledge/
  │
  ├─> For each document:
  │   ├─> Read content
  │   ├─> Split into chunks (chunk_text)
  │   ├─> Generate embeddings (encode)
  │   └─> Store in database (add_document)
  │
  └─> Display statistics
```

## Design Patterns

### Singleton Pattern
Used for resource-intensive objects:
- `get_embedding_model()` - Embedding model
- `get_vector_store()` - Database connection
- `get_ollama_client()` - LLM client
- `get_rag_retriever()` - RAG system

**Benefits:**
- Single model loading
- Shared database connection
- Reduced memory usage

### Factory Pattern
Used for object creation:
- `create_bot()` - Bot initialization

**Benefits:**
- Encapsulated setup logic
- Consistent configuration

### Decorator Pattern
Used for caching:
- `@lru_cache` on `_cached_answer()`

**Benefits:**
- Faster repeated queries
- Reduced LLM calls

## Key Features

### Modular Architecture
- **Separation of concerns**: Each module has a single responsibility
- **Easy testing**: Modules can be tested independently
- **Maintainability**: Changes in one module don't affect others

### Singleton Resources
- **Memory efficient**: Models loaded once
- **Connection pooling**: Single database connection
- **Performance**: Avoid repeated initialization

### Error Handling
- **Graceful degradation**: Errors don't crash the bot
- **User-friendly messages**: Clear error communication
- **Logging**: Track issues for debugging

### Caching
- **Query caching**: LRU cache for repeated questions
- **Configurable**: Enable/disable via config
- **Performance**: Faster responses for common queries

## Extension Points

### Adding New Commands
1. Create handler function in `bot/handlers.py`
2. Register in `bot/bot.py` setup method
3. Update help text

### Adding New Knowledge Sources
1. Add documents to `knowledge/` directory
2. Run `python init_knowledge_base.py`
3. Restart bot

### Changing Embedding Model
1. Update `EMBEDDING_MODEL` in `.env`
2. Clear vector store
3. Reinitialize knowledge base

### Adding New LLM Provider
1. Create new client in `llm/` directory
2. Implement same interface as `OllamaClient`
3. Update `retriever.py` to use new client

## Performance Considerations

### Embedding Generation
- **First run**: Downloads model (~100MB)
- **Subsequent runs**: Loads from cache
- **Batch processing**: Efficient for multiple texts

### Vector Search
- **SQLite**: Good for <100K chunks
- **Cosine similarity**: O(n) complexity
- **Upgrade path**: Use Pinecone/Weaviate for scale

### LLM Inference
- **Local models**: Privacy, no API costs
- **Trade-off**: Speed vs. quality
- **Optimization**: Use smaller models for faster responses

## Security Considerations

### Environment Variables
- Never commit `.env` file
- Use `.env.example` as template
- Rotate bot token if exposed

### Data Privacy
- All processing local
- No data sent to external APIs (except Telegram)
- Knowledge base stays on your machine

### Input Validation
- Command parsing validates input
- Error handling prevents crashes
- Rate limiting via Telegram API

## Testing Strategy

### Unit Tests
- Test individual functions
- Mock external dependencies
- Verify edge cases

### Integration Tests
- Test module interactions
- Verify data flow
- Check error propagation

### System Tests
- End-to-end testing
- Use `test_setup.py`
- Verify all components

## Deployment Options

### Local Development
```bash
python main.py
```

### Background Service (Linux)
```bash
nohup python main.py &
```

### Docker Container
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "main.py"]
```

### Cloud Deployment
- AWS EC2 / Azure VM
- Google Cloud Run
- Heroku
- Railway

## Monitoring and Logging

### Current Logging
- Console output
- Error messages
- Statistics tracking

### Future Enhancements
- File-based logging
- Metrics collection
- Usage analytics
- Performance monitoring

## Maintenance

### Regular Tasks
- Update dependencies: `pip install -U -r requirements.txt`
- Update Ollama models: `ollama pull <model>`
- Backup vector store: Copy `vector_store.db`
- Review logs for errors

### Troubleshooting
1. Check `test_setup.py` output
2. Verify Ollama is running
3. Check bot token validity
4. Review error messages
5. Test with simple queries

## Future Improvements

### Planned Features
- [ ] Multi-language support
- [ ] Image understanding
- [ ] Voice message support
- [ ] User authentication
- [ ] Usage quotas
- [ ] Advanced analytics

### Performance Optimizations
- [ ] Async vector search
- [ ] Batch query processing
- [ ] Redis caching layer
- [ ] Model quantization

### Architecture Enhancements
- [ ] Plugin system
- [ ] Multiple knowledge bases
- [ ] Custom embedding models
- [ ] Hybrid search (vector + keyword)

---

This modular architecture ensures the bot is maintainable, extensible, and performant while keeping the codebase clean and organized.

"""Main entry point for Mini-RAG Telegram Bot."""

import sys
import config
from bot.bot import create_bot
from llm.ollama_client import get_ollama_client
from rag.embeddings import get_embedding_model
from rag.vector_store import get_vector_store, chunk_text


def check_prerequisites():
    """Check if all prerequisites are met."""
    print("Checking prerequisites...")

    # Validate configuration
    try:
        config.validate_config()
        print("Configuration valid")
    except ValueError as e:
        print(f"Configuration error: {e}")
        return False

    # Check Ollama service
    print("Checking Ollama service...")
    llm_client = get_ollama_client()
    if not llm_client.is_available():
        print("Ollama service is not available")
        print("   Please start Ollama: https://ollama.ai")
        return False
    print("Ollama service is running")

    print(f"Checking model: {config.OLLAMA_MODEL}...")
    try:
        if not llm_client.check_model():
            print(f"Model '{config.OLLAMA_MODEL}' might not be available")
            print(f"   If the bot doesn't work, run: ollama pull {config.OLLAMA_MODEL}")
            print("   Continuing anyway...")
        else:
            print(f"Model '{config.OLLAMA_MODEL}' is available")
    except Exception as e:
        print(f"Could not verify model (this is OK): {e}")
        print(f"   If the bot doesn't work, run: ollama pull {config.OLLAMA_MODEL}")

    return True


def initialize_knowledge_base():
    """Initialize knowledge base from documents."""
    print("\nInitializing knowledge base...")

    knowledge_dir = config.KNOWLEDGE_DIR

    # Check if knowledge directory has files
    doc_files = list(knowledge_dir.glob("*.md")) + list(knowledge_dir.glob("*.txt"))

    if not doc_files:
        print(f"No documents found in {knowledge_dir}")
        print("   Add .md or .txt files to the knowledge directory")
        return False

    print(f"Found {len(doc_files)} documents")

    # Initialize vector store
    vector_store = get_vector_store()

    # Check if already initialized
    stats = vector_store.get_stats()
    if stats["documents"] > 0:
        print(
            f"Knowledge base already initialized ({stats['documents']} docs, {stats['chunks']} chunks)"
        )
        response = input("Do you want to re-initialize? (y/N): ").strip().lower()
        if response != "y":
            return True
        vector_store.clear()

    # Load and process documents
    print("Loading embedding model...")
    get_embedding_model()  # Initialize embedding model

    print("Processing documents...")
    for doc_file in doc_files:
        print(f"   Processing: {doc_file.name}")

        # Read document
        content = doc_file.read_text(encoding="utf-8")

        # Chunk document
        chunks = chunk_text(content)

        # Add to vector store
        vector_store.add_document(
            filename=doc_file.name, content=content, chunks=chunks
        )

    # Show final stats
    stats = vector_store.get_stats()
    print("\nKnowledge base initialized!")
    print(f"   Documents: {stats['documents']}")
    print(f"   Chunks: {stats['chunks']}")

    return True


def main():
    """Main function."""
    print("=" * 60)
    print("Mini-RAG Telegram Bot")
    print("=" * 60)

    # Check prerequisites
    if not check_prerequisites():
        print("\nPrerequisites not met. Please fix the issues above.")
        sys.exit(1)

    # Initialize knowledge base
    if not initialize_knowledge_base():
        print("\nWarning: Knowledge base not initialized")
        print("   The bot will run but may not have any knowledge to answer from.")
        response = input("Continue anyway? (y/N): ").strip().lower()
        if response != "y":
            sys.exit(1)

    # Create and run bot
    print("\n" + "=" * 60)
    try:
        bot = create_bot()
        bot.run()
    except KeyboardInterrupt:
        print("\n\nShutting down gracefully...")
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

"""Utility script to initialize the knowledge base."""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

import config
from rag.embeddings import get_embedding_model
from rag.vector_store import get_vector_store, chunk_text


def main():
    """Initialize knowledge base from documents."""
    print("=" * 60)
    print("Knowledge Base Initialization")
    print("=" * 60)
    
    knowledge_dir = config.KNOWLEDGE_DIR
    
    # Check if knowledge directory has files
    doc_files = list(knowledge_dir.glob("*.md")) + list(knowledge_dir.glob("*.txt"))
    
    if not doc_files:
        print(f"\nNo documents found in {knowledge_dir}")
        print("   Add .md or .txt files to the knowledge directory")
        return
    
    print(f"\nFound {len(doc_files)} documents:")
    for doc in doc_files:
        print(f"   - {doc.name}")
    
    # Initialize vector store
    vector_store = get_vector_store()
    
    # Check if already initialized
    stats = vector_store.get_stats()
    if stats['documents'] > 0:
        print(f"\nKnowledge base already has {stats['documents']} documents")
        response = input("Clear and re-initialize? (y/N): ").strip().lower()
        if response == 'y':
            vector_store.clear()
            print("Cleared existing knowledge base")
        else:
            print("Keeping existing knowledge base")
            return
    
    # Load embedding model
    print("\nLoading embedding model...")
    get_embedding_model()
    
    # Process documents
    print("\nProcessing documents...")
    for doc_file in doc_files:
        print(f"\n   Processing: {doc_file.name}")
        
        # Read document
        content = doc_file.read_text(encoding='utf-8')
        print(f"   Size: {len(content)} characters")
        
        # Chunk document
        chunks = chunk_text(content)
        print(f"   Chunks: {len(chunks)}")
        
        # Add to vector store
        vector_store.add_document(
            filename=doc_file.name,
            content=content,
            chunks=chunks
        )
    
    # Show final stats
    stats = vector_store.get_stats()
    print("\n" + "=" * 60)
    print("Knowledge Base Initialized Successfully!")
    print("=" * 60)
    print(f"Total Documents: {stats['documents']}")
    print(f"Total Chunks: {stats['chunks']}")
    print(f"Embedding Model: {config.EMBEDDING_MODEL}")
    print(f"Database: {config.DB_PATH}")
    print("\nYou can now run the bot with: python main.py")


if __name__ == "__main__":
    main()

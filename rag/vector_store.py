"""SQLite vector store for document embeddings."""

import sqlite3
import numpy as np
from pathlib import Path
from typing import List, Tuple
import config
from rag.embeddings import get_embedding_model


class VectorStore:
    """SQLite-based vector store for document chunks."""
    
    def __init__(self, db_path: Path = config.DB_PATH):
        """Initialize vector store.
        
        Args:
            db_path: Path to SQLite database
        """
        self.db_path = db_path
        self.conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self._create_tables()
    
    def _create_tables(self):
        """Create necessary database tables."""
        cursor = self.conn.cursor()
        
        # Documents table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Chunks table with embeddings
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                chunk_text TEXT NOT NULL,
                chunk_index INTEGER NOT NULL,
                embedding BLOB NOT NULL,
                FOREIGN KEY (document_id) REFERENCES documents(id)
            )
        """)
        
        # Create index for faster retrieval
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_document_id 
            ON chunks(document_id)
        """)
        
        self.conn.commit()
    
    def add_document(
        self,
        filename: str,
        content: str,
        chunks: List[str]
    ) -> int:
        """Add a document and its chunks to the store.
        
        Args:
            filename: Name of the document
            content: Full document content
            chunks: List of text chunks
            
        Returns:
            Document ID
        """
        cursor = self.conn.cursor()
        
        # Insert document
        cursor.execute(
            "INSERT INTO documents (filename, content) VALUES (?, ?)",
            (filename, content)
        )
        doc_id = cursor.lastrowid
        
        # Generate embeddings for chunks
        embedding_model = get_embedding_model()
        embeddings = embedding_model.encode(chunks, show_progress=True)
        
        # Insert chunks with embeddings
        for idx, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
            embedding_blob = embedding.tobytes()
            cursor.execute(
                """INSERT INTO chunks 
                   (document_id, chunk_text, chunk_index, embedding) 
                   VALUES (?, ?, ?, ?)""",
                (doc_id, chunk, idx, embedding_blob)
            )
        
        self.conn.commit()
        print(f"Added document '{filename}' with {len(chunks)} chunks")
        return doc_id
    
    def search(
        self,
        query_embedding: np.ndarray,
        top_k: int = config.TOP_K_RETRIEVAL
    ) -> List[Tuple[str, float]]:
        """Search for similar chunks using cosine similarity.
        
        Args:
            query_embedding: Query embedding vector
            top_k: Number of top results to return
            
        Returns:
            List of (chunk_text, similarity_score) tuples
        """
        cursor = self.conn.cursor()
        cursor.execute("SELECT chunk_text, embedding FROM chunks")
        
        results = []
        for chunk_text, embedding_blob in cursor.fetchall():
            # Convert blob back to numpy array
            chunk_embedding = np.frombuffer(embedding_blob, dtype=np.float32)
            
            # Calculate cosine similarity
            similarity = self._cosine_similarity(query_embedding, chunk_embedding)
            results.append((chunk_text, similarity))
        
        # Sort by similarity and return top-k
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]
    
    @staticmethod
    def _cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
        """Calculate cosine similarity between two vectors.
        
        Args:
            a: First vector
            b: Second vector
            
        Returns:
            Cosine similarity score
        """
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
    
    def clear(self):
        """Clear all documents and chunks from the store."""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM chunks")
        cursor.execute("DELETE FROM documents")
        self.conn.commit()
        print("Vector store cleared")
    
    def get_stats(self) -> dict:
        """Get statistics about the vector store.
        
        Returns:
            Dictionary with document and chunk counts
        """
        cursor = self.conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM documents")
        doc_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM chunks")
        chunk_count = cursor.fetchone()[0]
        
        return {
            "documents": doc_count,
            "chunks": chunk_count
        }
    
    def close(self):
        """Close database connection."""
        self.conn.close()


def chunk_text(text: str, chunk_size: int = config.CHUNK_SIZE, overlap: int = config.CHUNK_OVERLAP) -> List[str]:
    """Split text into overlapping chunks.
    
    Args:
        text: Text to chunk
        chunk_size: Size of each chunk in characters
        overlap: Overlap between chunks
        
    Returns:
        List of text chunks
    """
    chunks = []
    start = 0
    text_length = len(text)
    
    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        
        # Only add non-empty chunks
        if chunk.strip():
            chunks.append(chunk.strip())
        
        start += chunk_size - overlap
    
    return chunks


# Global instance
_vector_store = None


def get_vector_store() -> VectorStore:
    """Get or create global vector store instance.
    
    Returns:
        VectorStore instance
    """
    global _vector_store
    if _vector_store is None:
        _vector_store = VectorStore()
    return _vector_store

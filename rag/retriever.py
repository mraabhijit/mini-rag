"""RAG retriever for question answering."""

from typing import List, Tuple
from functools import lru_cache
import config
from rag.embeddings import get_embedding_model
from rag.vector_store import get_vector_store
from llm.ollama_client import get_ollama_client


class RAGRetriever:
    """Retrieval-Augmented Generation system."""
    
    def __init__(self):
        """Initialize RAG retriever."""
        self.embedding_model = get_embedding_model()
        self.vector_store = get_vector_store()
        self.llm_client = get_ollama_client()
    
    def retrieve(self, query: str, top_k: int = config.TOP_K_RETRIEVAL) -> List[Tuple[str, float]]:
        """Retrieve relevant chunks for a query.
        
        Args:
            query: User query
            top_k: Number of chunks to retrieve
            
        Returns:
            List of (chunk_text, similarity_score) tuples
        """
        # Encode query
        query_embedding = self.embedding_model.encode_query(query)
        
        # Search vector store
        results = self.vector_store.search(query_embedding, top_k=top_k)
        
        return results
    
    def answer_query(
        self,
        query: str,
        use_cache: bool = config.ENABLE_CACHE
    ) -> str:
        """Answer a query using RAG.
        
        Args:
            query: User query
            use_cache: Whether to use caching
            
        Returns:
            Generated answer
        """
        if use_cache:
            return self._cached_answer(query)
        else:
            return self._generate_answer(query)
    
    @lru_cache(maxsize=config.CACHE_SIZE)
    def _cached_answer(self, query: str) -> str:
        """Cached version of answer generation.
        
        Args:
            query: User query
            
        Returns:
            Generated answer
        """
        return self._generate_answer(query)
    
    def _generate_answer(self, query: str) -> str:
        """Generate answer for a query.
        
        Args:
            query: User query
            
        Returns:
            Generated answer
        """
        # Retrieve relevant chunks
        results = self.retrieve(query)
        
        if not results:
            return "I don't have enough information to answer that question."
        
        # Build context from retrieved chunks
        context = "\n\n".join([
            f"[Relevance: {score:.2f}]\n{chunk}"
            for chunk, score in results
        ])
        
        # Build prompt
        prompt = config.RAG_PROMPT_TEMPLATE.format(
            context=context,
            question=query
        )
        
        # Generate answer using LLM
        answer = self.llm_client.generate(
            prompt=prompt,
            system_prompt=config.SYSTEM_PROMPT
        )
        
        return answer
    
    def get_context_for_query(self, query: str) -> str:
        """Get retrieved context for a query (for debugging).
        
        Args:
            query: User query
            
        Returns:
            Retrieved context as string
        """
        results = self.retrieve(query)
        
        context = "\n\n".join([
            f"[Score: {score:.3f}]\n{chunk[:200]}..."
            for chunk, score in results
        ])
        
        return context or "No relevant context found."


# Global instance
_rag_retriever = None


def get_rag_retriever() -> RAGRetriever:
    """Get or create global RAG retriever instance.
    
    Returns:
        RAGRetriever instance
    """
    global _rag_retriever
    if _rag_retriever is None:
        _rag_retriever = RAGRetriever()
    return _rag_retriever

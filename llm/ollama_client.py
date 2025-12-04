"""Ollama client for LLM inference."""

import ollama
from typing import Optional
import config


class OllamaClient:
    """Client for interacting with Ollama LLM."""
    
    def __init__(
        self,
        model: str = config.OLLAMA_MODEL,
        base_url: str = config.OLLAMA_BASE_URL
    ):
        """Initialize Ollama client.
        
        Args:
            model: Name of the Ollama model to use
            base_url: Base URL for Ollama API
        """
        self.model = model
        self.base_url = base_url
        self.client = ollama.Client(host=base_url)
    
    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = config.LLM_TEMPERATURE,
        max_tokens: int = config.LLM_MAX_TOKENS
    ) -> str:
        """Generate text using Ollama.
        
        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            
        Returns:
            Generated text response
        """
        try:
            messages = []
            
            if system_prompt:
                messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            response = self.client.chat(
                model=self.model,
                messages=messages,
                options={
                    "temperature": temperature,
                    "num_predict": max_tokens
                }
            )
            
            return response['message']['content']
            
        except Exception as e:
            print(f"Error generating response: {e}")
            return f"Sorry, I encountered an error: {str(e)}"
    
    def is_available(self) -> bool:
        """Check if Ollama service is available.
        
        Returns:
            True if service is available, False otherwise
        """
        try:
            self.client.list()
            return True
        except Exception as e:
            print(f"Ollama service not available: {e}")
            return False
    
    def check_model(self) -> bool:
        """Check if the configured model is available.
        
        Returns:
            True if model is available, False otherwise
        """
        try:
            response = self.client.list()
            
            if hasattr(response, 'models'):
                models = response.models
            elif isinstance(response, dict):
                models = response.get('models', [])
            else:
                models = []
            
            # Extract model names
            model_names = []
            for m in models:
                if hasattr(m, 'model'):
                    name = m.model
                elif isinstance(m, dict):
                    name = m.get('model') or m.get('name', '')
                else:
                    continue
                
                if name:
                    model_names.append(name)
                    # Also add without tag if it has one
                    if ':' in name:
                        model_names.append(name.split(':')[0])
            
            model_base = self.model.split(':')[0] if ':' in self.model else self.model
            
            return (self.model in model_names or 
                    model_base in model_names or
                    any(self.model in name for name in model_names))
                    
        except Exception as e:
            print(f"Error checking model: {e}")
            return False


# Global instance
_ollama_client = None


def get_ollama_client() -> OllamaClient:
    """Get or create global Ollama client instance.
    
    Returns:
        OllamaClient instance
    """
    global _ollama_client
    if _ollama_client is None:
        _ollama_client = OllamaClient()
    return _ollama_client

"""Telegram bot command handlers."""

from telegram import Update
from typing import Dict, List
import config
from rag.retriever import get_rag_retriever
from rag.vector_store import get_vector_store


# Store conversation history per user
conversation_history: Dict[int, List[str]] = {}


def start_command(update: Update, context):
    """Handle /start command.
    
    Args:
        update: Telegram update object
        context: Callback context
    """
    welcome_message = """
**Welcome to Mini-RAG Bot!**

I'm an AI assistant powered by a local knowledge base and LLM.

**Available Commands:**
/help - Show this help message
/ask <query> - Ask me anything from my knowledge base
/summarize - Summarize our recent conversation
/stats - Show knowledge base statistics

**Example:**
`/ask What is machine learning?`

Let's get started! 
    """
    update.message.reply_text(welcome_message, parse_mode='Markdown')


def help_command(update: Update, context):
    """Handle /help command.
    
    Args:
        update: Telegram update object
        context: Callback context
    """
    help_text = """
**Mini-RAG Bot Help**

**Commands:**

`/ask <your question>`
Ask questions and get answers from the knowledge base.
Example: `/ask How does RAG work?`

`/summarize`
Get a summary of our recent conversation.

`/stats`
View knowledge base statistics (documents, chunks).

`/help`
Show this help message.

**How it works:**
1. You ask a question
2. I search my knowledge base for relevant information
3. I use a local LLM to generate a helpful answer
4. All processing happens locally - your data stays private!

**Tips:**
- Be specific with your questions
- I work best with questions related to my knowledge base
- If I don't know something, I'll let you know!
    """
    update.message.reply_text(help_text, parse_mode='Markdown')


def ask_command(update: Update, context):
    """Handle /ask command.
    
    Args:
        update: Telegram update object
        context: Callback context
    """
    user_id = update.effective_user.id
    
    # Extract query from command
    if not context.args:
        update.message.reply_text(
            "Please provide a question after /ask\n\n"
            "Example: `/ask What is machine learning?`",
            parse_mode='Markdown'
        )
        return
    
    query = " ".join(context.args)
    
    # Send "thinking" message
    thinking_msg = update.message.reply_text("Searching knowledge base...")
    
    try:
        # Get RAG retriever and generate answer
        retriever = get_rag_retriever()
        answer = retriever.answer_query(query)
        
        # Store in conversation history
        if user_id not in conversation_history:
            conversation_history[user_id] = []
        
        conversation_history[user_id].append(f"Q: {query}")
        conversation_history[user_id].append(f"A: {answer}")
        
        # Keep only recent history
        if len(conversation_history[user_id]) > config.MAX_CONVERSATION_HISTORY * 2:
            conversation_history[user_id] = conversation_history[user_id][-config.MAX_CONVERSATION_HISTORY * 2:]
        
        # Delete thinking message and send answer
        thinking_msg.delete()
        update.message.reply_text(f"**Answer:**\n\n{answer}", parse_mode='Markdown')
        
    except Exception as e:
        thinking_msg.delete()
        update.message.reply_text(
            f"Sorry, I encountered an error: {str(e)}\n\n"
            "Please make sure Ollama is running and the model is available."
        )


def summarize_command(update: Update, context):
    """Handle /summarize command.
    
    Args:
        update: Telegram update object
        context: Callback context
    """
    user_id = update.effective_user.id
    
    if user_id not in conversation_history or not conversation_history[user_id]:
        update.message.reply_text(
            "No conversation history to summarize yet. "
            "Start by asking me questions with /ask!"
        )
        return
    
    # Send "thinking" message
    thinking_msg = update.message.reply_text("Summarizing conversation...")
    
    try:
        # Build conversation context
        history = "\n".join(conversation_history[user_id])
        
        # Use LLM to summarize
        from llm.ollama_client import get_ollama_client
        llm_client = get_ollama_client()
        
        summary_prompt = f"""Please provide a concise summary of this conversation:

{history}

Summary:"""
        
        summary = llm_client.generate(
            prompt=summary_prompt,
            system_prompt="You are a helpful assistant that summarizes conversations concisely."
        )
        
        thinking_msg.delete()
        update.message.reply_text(
            f"**Conversation Summary:**\n\n{summary}",
            parse_mode='Markdown'
        )
        
    except Exception as e:
        thinking_msg.delete()
        update.message.reply_text(f"Error generating summary: {str(e)}")


def stats_command(update: Update, context):
    """Handle /stats command.
    
    Args:
        update: Telegram update object
        context: Callback context
    """
    try:
        vector_store = get_vector_store()
        stats = vector_store.get_stats()
        
        stats_text = f"""
**Knowledge Base Statistics**

Documents: {stats['documents']}
Chunks: {stats['chunks']}

Embedding Model: `{config.EMBEDDING_MODEL}`
LLM Model: `{config.OLLAMA_MODEL}`
Top-K Retrieval: {config.TOP_K_RETRIEVAL}
        """
        
        update.message.reply_text(stats_text, parse_mode='Markdown')
        
    except Exception as e:
        update.message.reply_text(f"Error getting stats: {str(e)}")


def handle_message(update: Update, context):
    """Handle regular text messages (not commands).
    
    Args:
        update: Telegram update object
        context: Callback context
    """
    message_text = update.message.text
    
    # Treat regular messages as /ask queries
    user_id = update.effective_user.id
    
    # Send "thinking" message
    thinking_msg = update.message.reply_text("Let me check...")
    
    try:
        # Get RAG retriever and generate answer
        retriever = get_rag_retriever()
        answer = retriever.answer_query(message_text)
        
        # Store in conversation history
        if user_id not in conversation_history:
            conversation_history[user_id] = []
        
        conversation_history[user_id].append(f"Q: {message_text}")
        conversation_history[user_id].append(f"A: {answer}")
        
        # Keep only recent history
        if len(conversation_history[user_id]) > config.MAX_CONVERSATION_HISTORY * 2:
            conversation_history[user_id] = conversation_history[user_id][-config.MAX_CONVERSATION_HISTORY * 2:]
        
        # Delete thinking message and send answer
        thinking_msg.delete()
        update.message.reply_text(answer)
        
    except Exception as e:
        thinking_msg.delete()
        update.message.reply_text(
            f"Sorry, I encountered an error: {str(e)}\n\n"
            "Try using /ask <your question> or check if Ollama is running."
        )


def error_handler(update: Update, context):
    """Handle errors.
    
    Args:
        update: Telegram update object
        context: Callback context
    """
    print(f"Update {update} caused error {context.error}")
    
    if update and update.effective_message:
        update.effective_message.reply_text(
            "An unexpected error occurred. Please try again later."
        )

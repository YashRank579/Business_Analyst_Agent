"""
Centralized LLM initialization.
All agents import the LLM instance from here to avoid duplication.
"""

from langchain_groq import ChatGroq
from config.settings import GROQ_API_KEY, LLM_MODEL, LLM_TEMPERATURE


def get_llm() -> ChatGroq:
    """
    Create and return a configured ChatGroq LLM instance.
    Raises ValueError if the API key is missing.
    """
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is not set. "
            "Please add it to your .env file (see .env.example)."
        )

    return ChatGroq(
        api_key=GROQ_API_KEY,
        model=LLM_MODEL,
        temperature=LLM_TEMPERATURE,
    )

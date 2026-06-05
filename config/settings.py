"""
Centralized configuration for the AI Business Analyst Agent.
Loads environment variables and exposes settings as module-level constants.
"""

import os
from dotenv import load_dotenv

# Load .env file from project root
load_dotenv()

# ── API Keys ──────────────────────────────────────────────────────────
GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY", "")

# ── LLM Settings ─────────────────────────────────────────────────────
LLM_MODEL: str = "llama-3.3-70b-versatile"
LLM_TEMPERATURE: float = 0.2

# ── Embedding Settings ───────────────────────────────────────────────
EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

# ── ChromaDB Settings ────────────────────────────────────────────────
CHROMA_PERSIST_DIR: str = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "chroma_db"
)

# ── Tavily Search Settings ───────────────────────────────────────────
TAVILY_MAX_RESULTS: int = 5


def validate_api_keys() -> dict[str, bool]:
    """Check which API keys are configured. Returns a dict of key-name → is_set."""
    return {
        "GROQ_API_KEY": bool(GROQ_API_KEY),
        "TAVILY_API_KEY": bool(TAVILY_API_KEY),
    }

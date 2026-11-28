"""Compatibility entry point for the configuration layer used in the lab."""

from utils.config import (  # Re-export a single, documented configuration source.
    GOOGLE_API_KEY,
    LLM_MODEL,
    MAX_TEXT_LENGTH,
    PINECONE_API_KEY,
    PINECONE_DIMENSION,
    PINECONE_INDEX_NAME,
    PINECONE_METRIC,
    config,
)

__all__ = [
    "config", "GOOGLE_API_KEY", "LLM_MODEL", "MAX_TEXT_LENGTH",
    "PINECONE_API_KEY", "PINECONE_DIMENSION", "PINECONE_INDEX_NAME", "PINECONE_METRIC",
]

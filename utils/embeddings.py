"""Gemini embedding factory with an explicit safe fallback boundary."""
import asyncio
from typing import Any

from utils.config import GOOGLE_API_KEY
from utils.utils import get_logger, is_quota_error

logger = get_logger(__name__)


def _ensure_event_loop() -> None:
    """Provide an event loop when Streamlit runs this code in a worker thread."""
    try:
        asyncio.get_event_loop()
    except RuntimeError:
        asyncio.set_event_loop(asyncio.new_event_loop())


def get_embeddings() -> Any | None:
    """Return a Gemini embeddings client, or ``None`` when cloud search is unavailable.

    Callers must treat ``None`` as a supported mode and use BM25 rather than
    crashing. This is intentional for classroom demos without credentials.
    """
    if not GOOGLE_API_KEY:
        logger.info("No Google API key: semantic search is disabled; BM25 remains available.")
        return None
    try:
        # Google/LangChain clients may look up the current event loop while they
        # initialize. Streamlit's ScriptRunner thread does not create one.
        _ensure_event_loop()
        from langchain_google_genai import GoogleGenerativeAIEmbeddings
        return GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001", google_api_key=GOOGLE_API_KEY)
    except Exception as error:  # Network, quota, or optional-package failures are non-fatal.
        level = logger.warning if is_quota_error(error) else logger.error
        level("Could not create embeddings client: %s", error)
        return None

"""Interactive lab: observe why overlap preserves context between chunks.

Run from the project root: ``python experiments/01_ingestion_and_chunking.py``.
Try the three prompts at the end before moving to hybrid search.
"""
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from utils.utils import load_pdf, split_text  # noqa: E402


def show_chunks(overlap: int) -> None:
    resume = PROJECT_ROOT / "data/resumes/Steven_Torres_Resume_07.pdf"
    text = load_pdf(str(resume))
    chunks = split_text(text, chunk_size=350, chunk_overlap=overlap)
    print(f"\nOverlap={overlap}; chunks={len(chunks)}")
    for number, chunk in enumerate(chunks[:3], 1):
        print(f"\n--- Chunk {number} ({len(chunk)} chars) ---\n{chunk[:350]}")


if __name__ == "__main__":
    show_chunks(overlap=0)
    show_chunks(overlap=100)
    print("\nExperiment: change chunk_size to 150, 700, and 1,000. Which version is easier to retrieve?")

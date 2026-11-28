"""Interactive lab: compare BM25-only, vector-only, and hybrid retrieval.

This lab stays useful without cloud credentials: it always demonstrates the
BM25 side, and prints a clear note when semantic search is unavailable.
"""
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from core.hybrid_indexer import HybridIndexer  # noqa: E402
from core.ingestion import load_resumes  # noqa: E402


def main() -> None:
    indexer = HybridIndexer()
    resumes = load_resumes(str(PROJECT_ROOT / "data/resumes"))
    indexer.index_resumes(resumes)
    query = "senior accountant with Excel, GAAP, and tax compliance experience"
    results = indexer.search_resumes(query, top_k=5)
    print(f"Query: {query}\n")
    for rank, result in enumerate(results, 1):
        print(f"{rank}. {result['name']} | BM25={result['bm25_score']:.3f} | "
              f"vector={result['vector_score']:.3f} | combined={result['combined_score']:.3f}")
    print("\nAblation: temporarily disable vector search, then compare rank changes. Discuss recall vs precision.")


if __name__ == "__main__":
    main()

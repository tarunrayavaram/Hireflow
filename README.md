# Hireflow Project - Intelligent Candidate Search and Evaluation

HireFlow is an Python 3.12+ lab that progressively builds an
AI recruitment system: PDF ingestion, chunking, structured parsing, BM25 and
vector retrieval, hybrid fusion, filters, multi-query expansion, reranking,
search routing, memory, RAGAS evaluation, and a Streamlit interface.

## Start here

```bash
cd "Hireflow Project"
python3 -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py --offline
```

The project uses the coherent LangChain 0.3 package family. Do not upgrade just
`langchain-core` or add `langchain-classic` 1.x: those packages require a newer,
incompatible core. If an earlier installation attempt partially installed
packages, recreate the virtual environment before retrying.

The offline baseline demonstrates BM25 without cloud credentials. Add genuine
Gemini and Pinecone credentials only to the local `.env` when the class is
ready to compare semantic and hybrid search. Never commit or display keys.

For the full CLI use `python main.py`; for the web UI use
`streamlit run streamlit/app.py` from the project root.

## Project map

```
Hireflow Project/
├── core/                 # ingestion, parsing, vector store, hybrid retrieval,
│                          # filters, reranking, routing, memory, evaluation
├── utils/                # Pydantic schemas, config, embeddings, query expansion
├── streamlit/app.py      # recruiter interface
├── data/resumes/         # synthetic resume corpus (supports 50+ PDFs)
├── data/jds/             # supplied Senior Accountant job description
├── configs/              # deliberate chunking and hybrid-search settings
├── experiments/          # runnable instructor demonstrations
├── debugging/            # exercises plus isolated solutions
├── tests/                # credential-free unit checks
├── .vscode/              # Run/Debug tasks and launch profiles
└── main.py               # CLI and offline baseline
```

The supplied synthetic corpus is included for scale testing. Use
`Steven_Torres_Resume_07.pdf` as the primary walkthrough example.

# Evidence-Aware Adaptive Retrieval for RAG

**Subtitle:** A Dynamic Retrieval and Evidence Verification Framework for High-Faithfulness LLMs

A terminal-based, four-member final-year B.Tech. CSE project. The research goal is to select suitable retrieval strategies for a query, verify whether the retrieved evidence is sufficient, and retrieve more evidence when necessary before generating a grounded answer.

## Current implementation

This repository now has a basic dense RAG foundation:

- Load PDF files and preserve source/page metadata.
- Split text into overlapping chunks.
- Generate local sentence-transformer embeddings.
- Store and search document chunks in ChromaDB.
- Generate answers locally through Ollama using retrieved context.
- Print source file and page references in the terminal.

This is a baseline—not the complete research contribution. BM25, hybrid retrieval, query routing, reranking, evidence sufficiency verification, iterative retrieval, and experiment evaluation are not implemented yet.

## Stack

- Python 3.10+
- LangChain
- PyPDF
- Hugging Face Sentence Transformers
- ChromaDB
- Ollama for local LLM inference

## Project layout

```text
Adaptive-RAG/
├── data/
│   ├── documents/             # Input PDFs; add your own documents here
│   └── chroma/                # Local persistent vector index (generated)
├── src/
│   ├── __init__.py
│   ├── config.py              # Environment-based paths and model settings
│   ├── document_loader.py     # PDF loading
│   ├── text_processor.py      # Text chunking
│   ├── embeddings.py          # Sentence-transformer setup
│   ├── vector_store.py        # Chroma index creation/loading
│   └── rag_pipeline.py        # Dense retrieval and grounded generation
├── tests/
│   └── test_text_processor.py
├── main.py                    # Terminal entry point
├── requirements.txt           # Runtime dependencies
├── requirements-dev.txt       # Test/development dependencies
├── .env.example               # Example local configuration
└── README.md
```

## Setup

### 1. Create and activate a virtual environment

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

For Command Prompt, activate with:

```cmd
.venv\Scripts\activate.bat
```

Python 3.10 or later is supported. If `py -3.12` is unavailable, substitute another installed supported version.

### 2. Install project dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

The first embedding-model use downloads the configured model from Hugging Face. Subsequent runs use the local cache.

### 3. Install and start Ollama

Install Ollama separately, then pull the default model:

```powershell
ollama pull llama3.2:3b
ollama serve
```

Keep Ollama running in a separate terminal. Change `LLM_MODEL` in `.env` if you use a different model already available in Ollama.

### 4. Configure and add PDFs

```powershell
Copy-Item .env.example .env
New-Item -ItemType Directory -Force data\documents
```

Place PDF files in `data\documents`. `.env` is local configuration and is excluded from Git.

## Run

Build or update the persistent vector index:

```powershell
python main.py --ingest
```

Ask one question:

```powershell
python main.py --query "What does the document say about the proposed method?"
```

Start an interactive terminal session:

```powershell
python main.py
```

Type `exit` or `quit` to end the interactive session. The first run may take longer while the embedding model is downloaded and loaded. Ollama must be running for answer generation.

## Tests

```powershell
python -m pytest
```

## Development roadmap

Implement and test each component independently. Do not mark planned features complete until they are implemented and evaluated.

1. **Basic RAG baseline — implemented:** PDF ingestion, chunking, dense retrieval, local generation, and source references.
2. **Retrieval enhancement — planned:** BM25, hybrid retrieval, and cross-encoder reranking.
3. **Research contribution — planned:** adaptive query routing, evidence sufficiency verification, and iterative retrieval.
4. **Evaluation — planned:** compare against direct LLM, dense, BM25, hybrid, and reranked baselines; report answer quality, evidence faithfulness, and retrieval cost.

No frontend, multimodal retrieval, autonomous agents, or model training from scratch are in scope.

## Team collaboration

Keep the module boundaries above stable so team members can work independently. Suggested ownership (adjust to team strengths):

| Work area | Suggested focus |
|---|---|
| Document processing | PDF parsing, metadata, chunking |
| Dense retrieval | Embeddings, Chroma, retrieval tests |
| Adaptive retrieval | Routing, evidence verification, iterative retrieval |
| Generation and evaluation | Prompting, terminal integration, baselines, metrics |

Coordinate interface changes before editing shared integration files such as `main.py` and `rag_pipeline.py`.

## Supporting materials

- [Adaptive-RAG research paper](2403.14403v2.pdf)
- [Project abstract](Batch10_RAG_abstract.pdf)

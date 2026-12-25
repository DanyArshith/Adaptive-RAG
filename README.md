# Evidence-Aware Adaptive Retrieval for RAG

## Project Title

**Evidence-Aware Adaptive Retrieval for Retrieval-Augmented Generation (RAG)**

**Subtitle:** A Dynamic Retrieval and Evidence Verification Framework for High-Faithfulness LLMs

## Project Overview

This is a 4-member final-year B.Tech. CSE project that develops a terminal-based Retrieval-Augmented Generation (RAG) system for PDF documents.

The system is designed to answer user questions using retrieved document evidence rather than relying only on an LLM's internal knowledge. It will adapt its retrieval strategy according to query characteristics, verify whether the retrieved evidence is sufficient, retrieve additional evidence when necessary, and generate an answer with source references.

This project is not intended to be only a conventional RAG application. Adaptive retrieval, evidence verification, iterative retrieval, and comparative evaluation are its main research contributions.

## Project Objective

Build an evidence-aware RAG framework that:

1. Loads and processes PDF documents.
2. Retrieves relevant passages using one or more retrieval strategies.
3. Selects an appropriate retrieval strategy based on the user's query.
4. Determines whether the available evidence is sufficient to answer.
5. Retrieves additional evidence when the first retrieval round is inadequate.
6. Generates grounded answers with source references.
7. Evaluates the proposed framework against basic RAG baselines.

## Planned System Architecture

### 1. Document Processing

- Load PDF documents.
- Extract text and preserve source metadata such as file name and page number.
- Clean extracted text.
- Split text into manageable overlapping chunks.

### 2. Retrieval

The final system will support multiple retrieval approaches:

- Dense semantic retrieval using embeddings.
- BM25 lexical retrieval.
- Hybrid retrieval combining lexical and semantic relevance.
- Cross-encoder reranking for selected evidence passages.

### 3. Adaptive Query Routing

The system will classify or route queries according to their retrieval needs. Potential routes include:

- Direct answer using the LLM without retrieval.
- Single-step retrieval for straightforward questions.
- Iterative retrieval for complex or evidence-dependent questions.

The routing decision should be based on observed query characteristics or a trained lightweight classifier, not hard-coded rules alone.

### 4. Evidence Verification

Before generating the final answer, the system will evaluate whether the retrieved passages:

- Relate to the question.
- Contain sufficient supporting information.
- Are internally consistent enough to support a grounded answer.

If evidence is insufficient, the system will reformulate or expand the search and retrieve more passages.

### 5. Answer Generation

The final answer will:

- Use retrieved evidence as supporting context.
- Avoid unsupported claims.
- State when the evidence is insufficient.
- Include source names and page references where available.

### 6. Evaluation

The adaptive framework will be compared with conventional baselines, such as:

- Direct LLM generation without retrieval.
- Basic dense RAG.
- BM25 RAG.
- Hybrid RAG.
- Reranked RAG.

Evaluation may include retrieval relevance, answer faithfulness, answer correctness, efficiency, and ablation studies.

## Technology Stack

- Python
- LangChain
- Hugging Face Sentence Transformers
- ChromaDB or FAISS
- BM25
- Cross-Encoder reranking
- Ollama for local LLM inference
- PyMuPDF or PyPDF
- Pandas
- Scikit-learn

The technologies in this section describe the planned implementation. Components should be documented as implemented only after they have been added and tested.

## Repository Structure

The repository will be organized into independent modules so team members can work with minimal conflicts:

```text
Evidence-Aware-RAG/
├── data/
│   └── documents/        # Source PDF documents
├── src/
│   ├── document_loader.py
│   ├── text_processor.py
│   ├── embeddings.py
│   ├── retrievers/
│   ├── router/
│   ├── verification/
│   ├── generator/
│   └── evaluation/
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

Exact module names may change as the implementation becomes more mature.

## Module Responsibilities

| Area | Responsible Work |
|---|---|
| Document Processing | PDF loading, text cleaning, chunking, and metadata handling |
| Dense Retrieval | Embedding generation and vector storage |
| Lexical and Hybrid Retrieval | BM25 and result fusion |
| Adaptive Routing | Query classification or strategy selection |
| Reranking | Cross-encoder based evidence ranking |
| Evidence Verification | Sufficiency and relevance checks |
| Iterative Retrieval | Follow-up queries and evidence expansion |
| Generation | Grounded answer prompts and source formatting |
| Evaluation | Baseline experiments and metrics |
| CLI Integration | Terminal workflow and module coordination |

Clear interfaces and a small shared data format should be used between modules. This allows the four team members to develop and test components independently.

## Current Implementation Status

The repository currently contains project documentation and reference PDFs. The LangChain implementation is expected to begin with a basic working RAG pipeline, followed by incremental modules.

Planned implementation stages:

- [ ] Set up the Python project and dependencies.
- [ ] Load and chunk PDF documents.
- [ ] Create embeddings and a vector index.
- [ ] Implement basic dense retrieval.
- [ ] Generate grounded answers with source metadata.
- [ ] Add BM25 and hybrid retrieval.
- [ ] Add cross-encoder reranking.
- [ ] Add adaptive query routing.
- [ ] Add evidence sufficiency verification.
- [ ] Add iterative retrieval.
- [ ] Build baseline and adaptive evaluations.
- [ ] Prepare final report and demonstration results.

## Development Approach

Development should proceed incrementally:

1. Build and test a basic RAG pipeline.
2. Add each retrieval component separately.
3. Integrate routing and evidence verification.
4. Implement iterative retrieval.
5. Measure the complete system against baselines.
6. Improve only after benchmark results identify a real problem.

The project should avoid unnecessary complexity and should not include:

- A frontend or web interface.
- Multimodal retrieval.
- Autonomous agents.
- Training language models from scratch.
- Features that are not required to demonstrate the research contribution.

## Team Collaboration

The project is designed for four team members:

- One team member may focus on document processing and data preparation.
- One may focus on dense and lexical retrieval.
- One may focus on routing, verification, and iterative retrieval.
- One may focus on answer generation, evaluation, and terminal integration.

These assignments are guidelines. Final ownership should account for team strengths and should preserve clear interfaces between modules.

## Setup

Detailed setup instructions will be added after the initial implementation is created.

At that stage, the instructions will cover:

- Python virtual environment creation.
- Dependency installation.
- Ollama installation and model download.
- PDF directory configuration.
- Vector index creation.
- Terminal program execution.

## References and Supporting Materials

Supporting project materials currently available in the repository:

- [`2403.14403v2.pdf`](2403.14403v2.pdf) - Adaptive-RAG research paper.
- [`Batch10_RAG_abstract.pdf`](Batch10_RAG_abstract.pdf) - Project batch abstract.

Technical references and academic citations will be added as implementation modules are completed and evaluated.

## Scope and Design Principle

The core design principle is **adaptive evidence-aware retrieval**. The system should choose the simplest sufficient retrieval strategy, retrieve more evidence only when needed, and generate answers only from evidence that supports them.
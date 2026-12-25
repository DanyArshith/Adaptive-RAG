import argparse
from pathlib import Path

from langchain_core.documents import Document

from src.config import CONFIG
from src.document_loader import load_pdf_directory
from src.embeddings import create_embedding_model
from src.rag_pipeline import BasicRAGPipeline
from src.text_processor import split_documents
from src.vector_store import build_vector_store


def build_index() -> None:
    documents = load_pdf_directory(CONFIG.documents_dir)
    if not documents:
        raise FileNotFoundError(
            f"No PDF files found in {CONFIG.documents_dir}. Add PDFs, then retry."
        )

    chunks = split_documents(
        documents,
        chunk_size=CONFIG.chunk_size,
        chunk_overlap=CONFIG.chunk_overlap,
    )
    CONFIG.chroma_dir.mkdir(parents=True, exist_ok=True)
    embeddings = create_embedding_model(CONFIG.embedding_model)
    build_vector_store(chunks, embeddings, str(CONFIG.chroma_dir))
    print(f"Added {len(chunks)} chunks from {len(documents)} PDF pages to the index.")


def print_answer(answer: str, documents: list[Document]) -> None:
    print(f"\nAnswer:\n{answer}")
    if documents:
        print("\nRetrieved sources:")
        for number, document in enumerate(documents, start=1):
            source = Path(document.metadata.get("source", "unknown")).name
            page = document.metadata.get("page")
            page_label = str(page + 1) if isinstance(page, int) else "unknown"
            print(f"- [Source {number}] {source}, page {page_label}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Ask questions about local PDF documents using basic dense RAG."
    )
    parser.add_argument(
        "--ingest",
        action="store_true",
        help="Load PDFs from the configured directory and add them to Chroma.",
    )
    parser.add_argument(
        "--query",
        help="Ask one question instead of starting an interactive session.",
    )
    args = parser.parse_args()

    if args.ingest:
        build_index()

    if not CONFIG.chroma_dir.exists():
        raise FileNotFoundError(
            f"No vector index found at {CONFIG.chroma_dir}. Run "
            "'python main.py --ingest' after adding PDFs."
        )

    pipeline = BasicRAGPipeline(
        chroma_dir=CONFIG.chroma_dir,
        embedding_model=CONFIG.embedding_model,
        llm_model=CONFIG.llm_model,
        top_k=CONFIG.top_k,
    )
    if args.query:
        answer, documents = pipeline.answer(args.query)
        print_answer(answer, documents)
        return

    print("Basic Dense RAG — type 'exit' or 'quit' to stop.")
    while True:
        try:
            question = input("\nQuestion: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if question.lower() in {"exit", "quit"}:
            return
        if not question:
            continue
        answer, documents = pipeline.answer(question)
        print_answer(answer, documents)


if __name__ == "__main__":
    main()

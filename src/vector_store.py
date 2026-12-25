import hashlib

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings


def build_vector_store(
    documents: list[Document],
    embeddings: Embeddings,
    persist_directory: str,
) -> Chroma:
    """Create or add documents to a persistent local Chroma collection."""
    if not documents:
        raise ValueError("Cannot build a vector store without document chunks")

    ids = [
        hashlib.sha256(
            (
                f"{document.metadata.get('source', '')}|"
                f"{document.metadata.get('page', '')}|{document.page_content}"
            ).encode("utf-8")
        ).hexdigest()
        for document in documents
    ]
    return Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        ids=ids,
        persist_directory=persist_directory,
    )


def load_vector_store(
    embeddings: Embeddings,
    persist_directory: str,
) -> Chroma:
    """Connect to a persistent Chroma collection."""
    return Chroma(
        embedding_function=embeddings,
        persist_directory=persist_directory,
    )

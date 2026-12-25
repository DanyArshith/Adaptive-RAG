from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


def load_pdf_directory(directory: str | Path) -> list[Document]:
    """Load PDFs directly inside the configured directory, not its subfolders."""
    directory = Path(directory)
    if not directory.is_dir():
        raise FileNotFoundError(f"PDF directory does not exist: {directory}")

    pdf_paths = sorted(directory.glob("*.pdf"))
    if not pdf_paths:
        return []

    documents: list[Document] = []
    for pdf_path in pdf_paths:
        documents.extend(PyPDFLoader(str(pdf_path)).load())
    return documents

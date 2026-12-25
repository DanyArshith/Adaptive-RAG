import pytest
from langchain_core.documents import Document

from src.text_processor import split_documents


def test_split_documents_preserves_source_metadata():
    document = Document(
        page_content="A " * 1200,
        metadata={"source": "paper.pdf", "page": 2},
    )

    chunks = split_documents([document], chunk_size=500, chunk_overlap=50)

    assert len(chunks) > 1
    assert all(chunk.metadata == document.metadata for chunk in chunks)


def test_split_documents_rejects_overlap_equal_to_chunk_size():
    with pytest.raises(ValueError, match="chunk_overlap"):
        split_documents(
            [Document(page_content="content")],
            chunk_size=100,
            chunk_overlap=100,
        )

from src.document_loader import load_pdf_directory


def test_load_pdf_directory_does_not_scan_subdirectories(tmp_path):
    documents_dir = tmp_path / "documents"
    nested_dir = documents_dir / "nested"
    nested_dir.mkdir(parents=True)
    (nested_dir / "outside.pdf").write_bytes(b"not parsed")

    assert load_pdf_directory(documents_dir) == []

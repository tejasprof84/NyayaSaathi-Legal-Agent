from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.ingestion.loader import ingest_documents, load_documents


def test_load_documents_reads_markdown_and_text(tmp_path):
    markdown_file = tmp_path / "note.md"
    markdown_file.write_text("# Title\n\nThis is a legal note with useful content.\n", encoding="utf-8")

    txt_file = tmp_path / "guide.txt"
    txt_file.write_text("This is plain text content.", encoding="utf-8")

    documents = load_documents(tmp_path)

    assert len(documents) == 2
    assert any(doc.source.endswith("note.md") for doc in documents)
    assert any("plain text content" in doc.content for doc in documents)


def test_ingest_documents_creates_multiple_chunks(tmp_path):
    sample_file = tmp_path / "sample.md"
    sample_file.write_text("word " * 120, encoding="utf-8")

    chunks = ingest_documents(tmp_path, chunk_size=40, chunk_overlap=10)

    assert len(chunks) > 1
    assert all(chunk.content for chunk in chunks)

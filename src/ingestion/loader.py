from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List


@dataclass
class Document:
    source: str
    content: str


@dataclass
class Chunk:
    source: str
    content: str
    chunk_id: int


def load_documents(folder: str | Path) -> List[Document]:
    root = Path(folder)
    documents: List[Document] = []

    if not root.exists():
        return documents

    for path in sorted(root.iterdir()):
        if not path.is_file():
            continue

        if path.suffix.lower() not in {".md", ".txt", ".json"}:
            continue

        content = path.read_text(encoding="utf-8")
        documents.append(Document(source=str(path.name), content=content))

    return documents


def ingest_documents(folder: str | Path, chunk_size: int = 500, chunk_overlap: int = 50) -> List[Chunk]:
    chunks: List[Chunk] = []
    documents = load_documents(folder)

    for doc_index, document in enumerate(documents):
        text = document.content.strip()
        if not text:
            continue

        words = text.split()
        start = 0
        chunk_id = 0

        while start < len(words):
            end = min(start + chunk_size, len(words))
            chunk_text = " ".join(words[start:end])
            chunks.append(
                Chunk(
                    source=document.source,
                    content=chunk_text,
                    chunk_id=(doc_index * 1000) + chunk_id,
                )
            )
            chunk_id += 1
            if end == len(words):
                break
            start = max(0, end - chunk_overlap)

    return chunks

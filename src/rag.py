from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict, Any

import numpy as np
from sentence_transformers import SentenceTransformer
import faiss


@dataclass
class DocumentChunk:
    text: str
    source: str
    chunk_id: int


class KnowledgeBaseRAG:
    """
    A simple local RAG pipeline for Markdown knowledge base files.

    Features:
    - Load all .md files from a folder
    - Split text into chunks
    - Embed chunks with sentence-transformers
    - Build a FAISS index
    - Retrieve top-k relevant chunks for a query
    """

    def __init__(
        self,
        knowledge_base_dir: str = "knowledge_base",
        embedding_model_name: str = "all-MiniLM-L6-v2",
        chunk_size: int = 500,
        chunk_overlap: int = 100,
    ) -> None:
        self.knowledge_base_dir = Path(knowledge_base_dir)
        self.embedding_model_name = embedding_model_name
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self.model = SentenceTransformer(self.embedding_model_name)
        self.chunks: List[DocumentChunk] = []
        self.index: faiss.IndexFlatL2 | None = None
        self.embeddings: np.ndarray | None = None

    def load_markdown_files(self) -> List[Dict[str, str]]:
        """
        Read all markdown files from the knowledge base directory.
        """
        if not self.knowledge_base_dir.exists():
            raise FileNotFoundError(
                f"Knowledge base directory not found: {self.knowledge_base_dir}"
            )

        documents: List[Dict[str, str]] = []
        md_files = sorted(self.knowledge_base_dir.glob("*.md"))

        if not md_files:
            raise FileNotFoundError(
                f"No markdown files found in: {self.knowledge_base_dir}"
            )

        for file_path in md_files:
            text = file_path.read_text(encoding="utf-8").strip()
            if text:
                documents.append(
                    {
                        "source": file_path.name,
                        "text": text,
                    }
                )

        return documents

    def split_text(self, text: str) -> List[str]:
        """
        Split text into overlapping chunks by character count.
        This is simple and stable for a first MVP.
        """
        text = text.strip()
        if not text:
            return []

        chunks: List[str] = []
        start = 0
        text_length = len(text)

        while start < text_length:
            end = min(start + self.chunk_size, text_length)
            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            if end == text_length:
                break

            start = max(end - self.chunk_overlap, 0)

        return chunks

    def build_chunks(self) -> List[DocumentChunk]:
        """
        Load markdown files and convert them into chunk objects.
        """
        documents = self.load_markdown_files()
        all_chunks: List[DocumentChunk] = []

        for doc in documents:
            split_chunks = self.split_text(doc["text"])
            for idx, chunk_text in enumerate(split_chunks):
                all_chunks.append(
                    DocumentChunk(
                        text=chunk_text,
                        source=doc["source"],
                        chunk_id=idx,
                    )
                )

        self.chunks = all_chunks
        return self.chunks

    def build_index(self) -> None:
        """
        Build embeddings and FAISS index from all chunks.
        """
        if not self.chunks:
            self.build_chunks()

        texts = [chunk.text for chunk in self.chunks]
        if not texts:
            raise ValueError("No chunks available to index.")

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=False,
            normalize_embeddings=True,
        )

        embeddings = embeddings.astype("float32")
        dimension = embeddings.shape[1]

        index = faiss.IndexFlatL2(dimension)
        index.add(embeddings)

        self.embeddings = embeddings
        self.index = index

    def retrieve(
        self,
        query: str,
        top_k: int = 3,
    ) -> List[Dict[str, Any]]:
        """
        Retrieve the most relevant chunks for a query.
        """
        if not query or not query.strip():
            raise ValueError("Query must be a non-empty string.")

        if self.index is None:
            self.build_index()

        assert self.index is not None  # for type checkers

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            show_progress_bar=False,
            normalize_embeddings=True,
        ).astype("float32")

        distances, indices = self.index.search(query_embedding, top_k)

        results: List[Dict[str, Any]] = []
        for rank, (idx, dist) in enumerate(zip(indices[0], distances[0]), start=1):
            if idx == -1:
                continue

            chunk = self.chunks[idx]
            results.append(
                {
                    "rank": rank,
                    "source": chunk.source,
                    "chunk_id": chunk.chunk_id,
                    "text": chunk.text,
                    "distance": float(dist),
                }
            )

        return results

    def retrieve_context(
        self,
        query: str,
        top_k: int = 3,
    ) -> str:
        """
        Return retrieved chunks as a single formatted context string,
        ready for prompt injection.
        """
        results = self.retrieve(query=query, top_k=top_k)

        formatted_sections = []
        for item in results:
            section = (
                f"[Source: {item['source']} | Chunk: {item['chunk_id']}]\n"
                f"{item['text']}"
            )
            formatted_sections.append(section)

        return "\n\n".join(formatted_sections)


if __name__ == "__main__":
    rag = KnowledgeBaseRAG(knowledge_base_dir="knowledge_base")
    rag.build_index()

    sample_query = "How should I analyze user conversion and business metrics?"
    results = rag.retrieve(sample_query, top_k=3)

    print("Top retrieved chunks:\n")
    for item in results:
        print(f"Rank: {item['rank']}")
        print(f"Source: {item['source']}")
        print(f"Chunk ID: {item['chunk_id']}")
        print(f"Distance: {item['distance']:.4f}")
        print(item["text"])
        print("-" * 80)
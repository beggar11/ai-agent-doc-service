import logging
import chromadb
from chromadb.config import Settings
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
from app.core.config import CHROMA_PERSIST_DIR

logger = logging.getLogger(__name__)

embedding_fn = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
chroma_client = chromadb.PersistentClient(path=CHROMA_PERSIST_DIR, settings=Settings(anonymized_telemetry=False))


def get_collection():
    return chroma_client.get_or_create_collection(
        name="documents",
        embedding_function=embedding_fn,
    )


def index_document(doc_id: int, content: str):
    if not content.strip():
        return
    try:
        collection = get_collection()
        existing = collection.get(where={"doc_id": str(doc_id)})
        if existing["ids"]:
            collection.delete(ids=existing["ids"])

        chunks = split_text(content)
        collection.add(
            ids=[f"{doc_id}_{i}" for i in range(len(chunks))],
            documents=chunks,
            metadatas=[{"doc_id": str(doc_id), "chunk_index": i} for i in range(len(chunks))],
        )
    except Exception as e:
        logger.error(f"Vector indexing failed for doc {doc_id}: {e}")


def remove_document(doc_id: int):
    try:
        collection = get_collection()
        existing = collection.get(where={"doc_id": str(doc_id)})
        if existing["ids"]:
            collection.delete(ids=existing["ids"])
    except Exception as e:
        logger.error(f"Vector removal failed for doc {doc_id}: {e}")


def search_similar(query: str, top_k: int = 5) -> list[dict]:
    try:
        collection = get_collection()
        results = collection.query(query_texts=[query], n_results=top_k)
        chunks = []
        if results["documents"] and results["documents"][0]:
            for i, doc_text in enumerate(results["documents"][0]):
                meta = results["metadatas"][0][i] if results["metadatas"] else {}
                distance = results["distances"][0][i] if results.get("distances") else 0
                chunks.append({"content": doc_text, "doc_id": meta.get("doc_id", ""), "score": float(distance)})
        return chunks
    except Exception as e:
        logger.error(f"Vector search failed: {e}")
        return []


def split_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    if len(text) <= chunk_size:
        return [text]
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

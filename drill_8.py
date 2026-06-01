"""Module 8 — Core Skills Drill: RAG Basics.

Three operational primitives for RAG: embed a sentence, verify a Weaviate
connection, ingest a small set of objects with externally-supplied vectors.

Submit by branching `drill-8-rag-basics`, opening a PR, pasting the PR URL
into TalentLMS → Module 8 → Core Skills Drill.
"""

import numpy as np
import weaviate
import sentence_transformers 
from sentence_transformers import SentenceTransformer



def embed_text(text: str) -> np.ndarray:
    """Return a 384-dim float32 numpy vector for the input string.

    Use sentence-transformers' all-MiniLM-L6-v2.

    Hint:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer("all-MiniLM-L6-v2")
        v = model.encode(text, convert_to_numpy=True).astype(np.float32)
    """
    
    model = SentenceTransformer("all-MiniLM-L6-v2")
    y = model.encode(text, convert_to_numpy=True).astype(np.float32)
    return y
    raise NotImplementedError("embed_text is not yet implemented")


def weaviate_ready(url: str) -> bool:
    """Return True if Weaviate at `url` is reachable and ready, else False.

    Wrap in try/except so a non-running Weaviate returns False rather than
    raising a connection error.
    """
    try:
        client = weaviate.Client(url)
        return client.is_ready()
    except:
        return False
    raise NotImplementedError("weaviate_ready is not yet implemented")


def ingest_corpus(client: weaviate.Client, class_name: str, items: list[dict]) -> int:
    """Ingest items into the named class. Return the count of ingested objects.

    Each item is {"title": str, "text": str, "vector": list[float]}.

    If the class does not exist, create it with:
      - properties: title (text), text (text, BM25-indexed)
      - vectorizer: "none"

    Use client.batch (or with client.batch as batch:) and remember to flush.
    Verify the count via:
      client.query.aggregate(class_name).with_meta_count().do()
    """
import weaviate

def ingest_corpus(client: weaviate.Client, class_name: str, items: list[dict]) -> int:
    """
    Ingest items into Weaviate and return final count.
    """

    try:
        schema = client.schema.get()
        existing_classes = [c["class"] for c in schema.get("classes", [])]

        if class_name not in existing_classes:
            client.schema.create_class({
                "class": class_name,
                "vectorizer": "none",
                "vectorIndexConfig": {"distance": "cosine"},
                "properties": [
                    {"name": "title", "dataType": ["text"]},
                    {"name": "text", "dataType": ["text"]}
                ],
            })
    except:
        raise RuntimeError("Failed to check or create schema")


    with client.batch as batch:
        for item in items:
            batch.add_data_object(
                data_object={
                    "title": item["title"],
                    "text": item["text"]
                },
                class_name=class_name,
                vector=item["vector"]  # مهم جدًا
            )


    result = (
        client.query
        .aggregate(class_name)
        .with_meta_count()
        .do()
    )

    count = result["data"]["Aggregate"][class_name][0]["meta"]["count"]

    return count
    raise NotImplementedError("ingest_corpus is not yet implemented")

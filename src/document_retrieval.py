import re
from rank_bm25 import BM25Okapi

import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


DATA_DIR = Path(__file__).resolve().parent.parent / "data"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


with (DATA_DIR / "rbc_2025_token_chunks.json").open(
    encoding="utf-8"
) as file:
    chunks = json.load(file)

embeddings = np.load(
    DATA_DIR / "rbc_2025_embeddings.npy"
)

model = SentenceTransformer(
    MODEL_NAME,
    device="cpu",
    model_kwargs={"use_safetensors": True}
)

def tokenize(text: str) -> list[str]:
    return re.findall(r"\w+", text.lower())

bm25 = BM25Okapi([
    tokenize(chunk["text"])
    for chunk in chunks
])

# def retrieve(query: str, top_k: int = 5):

#     query_embedding = model.encode(
#         query,
#         normalize_embeddings=True
#     )

#     scores = embeddings @ query_embedding

#     indices = np.argsort(scores)[::-1][:top_k]

#     return [
#         {
#             **chunks[index],
#             "score": float(scores[index])
#         }
#         for index in indices
#     ]

def retrieve(query: str, top_k: int = 5):

    # Semantic search
    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    semantic_scores = embeddings @ query_embedding

    # Keyword search
    keyword_scores = bm25.get_scores(tokenize(query))

    # Rank results from both methods
    semantic_indices = np.argsort(semantic_scores)[::-1]
    keyword_indices = np.argsort(keyword_scores)[::-1]

    # Combine rankings
    scores = np.zeros(len(chunks))

    for rank, index in enumerate(semantic_indices, start=1):
        scores[index] += 1 / (60 + rank)

    for rank, index in enumerate(keyword_indices, start=1):
        scores[index] += 1 / (60 + rank)

    indices = np.argsort(scores)[::-1][:top_k]

    return [
        {
            **chunks[index],
            "score": float(scores[index])
        }
        for index in indices
    ]


if __name__ == "__main__":

    query = input("Enter your question: ")

    results = retrieve(query)

    for rank, result in enumerate(results, start=1):

        print(f"\n--- Result {rank} ---")
        print(f"Page: {result['page_number']}")
        print(f"Similarity: {result['score']:.4f}")
        print(result["text"])
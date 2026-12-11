import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_boundary_chunks.json"
)

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def count_tokens(text: str, tokenizer) -> int:

    encoded = tokenizer(
        text,
        add_special_tokens=True,
        truncation=False
    )

    return len(encoded["input_ids"])


if __name__ == "__main__":

    model = SentenceTransformer(
        MODEL_NAME,
        device="cpu",
        model_kwargs={"use_safetensors": True}
    )

    tokenizer = model.tokenizer
    max_tokens = model.max_seq_length

    with INPUT_PATH.open("r", encoding="utf-8") as file:
        chunks = json.load(file)

    token_lengths = np.array([
        count_tokens(chunk["text"], tokenizer)
        for chunk in chunks
    ])

    oversized_indices = np.where(
        token_lengths > max_tokens
    )[0]

    print("\n--- Token Analysis ---")

    print(f"Total chunks: {len(chunks)}")
    print(f"Model token limit: {max_tokens}")
    print(f"Minimum tokens: {token_lengths.min()}")
    print(f"Maximum tokens: {token_lengths.max()}")
    print(f"Average tokens: {token_lengths.mean():.2f}")
    print(f"Median tokens: {np.median(token_lengths):.2f}")

    print(
        f"95th percentile: "
        f"{np.percentile(token_lengths, 95):.2f}"
    )

    print(
        f"Chunks exceeding limit: "
        f"{len(oversized_indices)}"
    )

    print(
        f"Percentage exceeding limit: "
        f"{len(oversized_indices) / len(chunks) * 100:.2f}%"
    )

    print("\n--- Sample Oversized Chunks ---")

    for index in oversized_indices[:3]:

        chunk = chunks[index]

        print(f"\nChunk ID: {chunk['chunk_id']}")
        print(f"Page: {chunk['page_number']}")
        print(f"Characters: {len(chunk['text'])}")
        print(f"Tokens: {token_lengths[index]}")
        print(chunk["text"])

import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


DATA_DIR = Path(__file__).resolve().parent.parent / "data"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


if __name__ == "__main__":

    with (DATA_DIR / "rbc_2025_token_chunks.json").open(
        encoding="utf-8"
    ) as file:
        chunks = json.load(file)

    model = SentenceTransformer(
        MODEL_NAME,
        device="cpu",
        model_kwargs={"use_safetensors": True}
    )

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        batch_size=16,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    np.save(
        DATA_DIR / "rbc_2025_embeddings.npy",
        embeddings
    )

    print(f"Total chunks: {len(chunks)}")
    print(f"Embedding shape: {embeddings.shape}")
    print("Embeddings saved successfully.")
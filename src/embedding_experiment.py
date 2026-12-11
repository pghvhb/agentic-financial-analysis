import numpy as np

from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


if __name__ == "__main__":

    model = SentenceTransformer(
        MODEL_NAME,
        device="cpu",
        model_kwargs={"use_safetensors": True}
    )

    sentences = [
        "The company's net income increased.",
        "The bank reported higher profits.",
        "The company hired more employees."
    ]

    embeddings = model.encode(
        sentences,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    print("\n--- Model Information ---")
    print(f"Model: {MODEL_NAME}")
    print(f"Maximum sequence length: {model.max_seq_length}")
    print(f"Embedding dimensions: {model.get_sentence_embedding_dimension()}")

    print("\n--- Embedding Information ---")
    print(f"Shape: {embeddings.shape}")
    print(f"Data type: {embeddings.dtype}")

    for sentence, embedding in zip(sentences, embeddings):

        print(f"\nSentence: {sentence}")
        print(f"First 10 values: {embedding[:10]}")
        print(f"Vector norm: {np.linalg.norm(embedding):.6f}")

    print("\n--- Similarity Matrix ---")

    similarity_matrix = embeddings @ embeddings.T

    print(similarity_matrix)

    # query = "How profitable was the company?"

    # query_embedding = model.encode(
    #     query,
    #     convert_to_numpy=True,
    #     normalize_embeddings=True
    # )

    # scores = embeddings @ query_embedding

    # ranked_indices = np.argsort(scores)[::-1]

    # print("\n--- Search Query ---")
    # print(query)

    # print("\n--- Ranked Results ---")

    # for rank, index in enumerate(ranked_indices, start=1):

    #     print(f"\nRank: {rank}")
    #     print(f"Sentence: {sentences[index]}")
    #     print(f"Similarity: {scores[index]:.6f}")


    queries = [
        "How profitable was the company?",
        "What was the company's net income?",
        "Did the bank report higher profits?",
        "Financial profitability and earnings",
        "How many employees did the company hire?"
    ]

    for query in queries:

        query_embedding = model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        scores = embeddings @ query_embedding

        ranked_indices = np.argsort(scores)[::-1]

        print(f"\n--- Query: {query} ---")

        for rank, index in enumerate(
            ranked_indices,
            start=1
        ):
            print(
                f"{rank}. {sentences[index]} "
                f"| Score: {scores[index]:.6f}"
            )

import json
from pathlib import Path

from sentence_transformers import SentenceTransformer

from document_chunking import DocumentChunk
from token_analysis import count_tokens


PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_boundary_chunks.json"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_token_chunks.json"
)

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

TOKEN_CHUNK_SIZE = 240
TOKEN_OVERLAP = 40


def split_oversized_chunk(
    chunk: DocumentChunk,
    tokenizer,
    max_tokens: int
) -> list[DocumentChunk]:

    if count_tokens(chunk.text, tokenizer) <= max_tokens:
        return [chunk]

    encoded = tokenizer(
        chunk.text,
        add_special_tokens=False,
        truncation=False,
        return_offsets_mapping=True
    )

    offsets = encoded["offset_mapping"]

    new_chunks = []
    start = 0

    while start < len(offsets):

        end = min(
            start + TOKEN_CHUNK_SIZE,
            len(offsets)
        )

        char_start = (
            0 if start == 0 else offsets[start][0]
        )

        char_end = (
            len(chunk.text)
            if end == len(offsets)
            else offsets[end][0]
        )

        new_text = chunk.text[char_start:char_end]

        # Recheck the actual tokenized length
        while count_tokens(new_text, tokenizer) > max_tokens:

            end -= 1

            if end <= start:
                raise ValueError("Unable to split chunk.")

            char_end = offsets[end][0]

            new_text = chunk.text[char_start:char_end]

        new_chunk = DocumentChunk(
            chunk_id=(
                f"{chunk.chunk_id}_t{len(new_chunks) + 1}"
            ),
            source=chunk.source,
            page_number=chunk.page_number,
            start_index=chunk.start_index + char_start,
            end_index=chunk.start_index + char_end,
            text=new_text
        )

        new_chunks.append(new_chunk)

        if end == len(offsets):
            break

        start = max(start + 1, end - TOKEN_OVERLAP)

    return new_chunks


if __name__ == "__main__":

    model = SentenceTransformer(
        MODEL_NAME,
        device="cpu",
        model_kwargs={"use_safetensors": True}
    )

    tokenizer = model.tokenizer
    max_tokens = model.max_seq_length

    with INPUT_PATH.open("r", encoding="utf-8") as file:
        data = json.load(file)

    original_chunks = [
        DocumentChunk.model_validate(item)
        for item in data
    ]

    all_chunks = []
    split_count = 0

    for chunk in original_chunks:

        results = split_oversized_chunk(
            chunk,
            tokenizer,
            max_tokens
        )

        if len(results) > 1:
            split_count += 1

        all_chunks.extend(results)

    token_lengths = [
        count_tokens(chunk.text, tokenizer)
        for chunk in all_chunks
    ]

    oversized_count = sum(
        length > max_tokens
        for length in token_lengths
    )

    if oversized_count:
        raise ValueError(
            "Oversized chunks remain after processing."
        )

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:

        json.dump(
            [chunk.model_dump() for chunk in all_chunks],
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\n--- Token Chunking Summary ---")
    print(f"Original chunks: {len(original_chunks)}")
    print(f"Chunks subdivided: {split_count}")
    print(f"Final chunks: {len(all_chunks)}")
    print(f"Maximum tokens: {max(token_lengths)}")
    print(f"Minimum tokens: {min(token_lengths)}")

    print(
        f"Average tokens: "
        f"{sum(token_lengths) / len(token_lengths):.2f}"
    )

    print(f"Oversized chunks remaining: {oversized_count}")

    print("\n--- Sample Subdivided Chunks ---")

    for chunk in all_chunks:

        if chunk.chunk_id.startswith(
            "rbc_2025_annual_report.pdf_p25_b2_t"
        ):

            print(f"\nChunk ID: {chunk.chunk_id}")
            print(f"Start index: {chunk.start_index}")
            print(f"End index: {chunk.end_index}")

            print(
                f"Tokens: {count_tokens(chunk.text, tokenizer)}"
            )

            print(chunk.text)

    print(f"\nOutput saved to: {OUTPUT_PATH}")

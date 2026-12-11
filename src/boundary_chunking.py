import json
from pathlib import Path

from document_chunking import DocumentChunk


PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_cleaned_pages.json"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_boundary_chunks.json"
)

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


def find_boundary(
    text: str,
    start: int,
    end: int
) -> int:

    minimum_end = start + (end - start) // 2

    separators = ["\n\n", ". ", "\n", " "]

    for separator in separators:

        position = text.rfind(
            separator,
            minimum_end,
            end
        )

        if position != -1:
            return position + len(separator)

    return end


def chunk_text(
    text: str,
    source: str,
    page_number: int,
    chunk_size: int = 1000,
    overlap: int = 200
) -> list[DocumentChunk]:

    if not 0 <= overlap < chunk_size // 2:
        raise ValueError(
            "Overlap must be non-negative "
            "and smaller than half the chunk size."
        )

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        if end < len(text):
            end = find_boundary(text, start, end)

        chunks.append(
            DocumentChunk(
                chunk_id=(
                    f"{source}_p{page_number}"
                    f"_b{len(chunks) + 1}"
                ),
                source=source,
                page_number=page_number,
                start_index=start,
                end_index=end,
                text=text[start:end]
            )
        )

        if end == len(text):
            break

        next_start = end - overlap

        # Avoid starting inside a word
        while (
            start < next_start
            and not text[next_start - 1].isspace()
        ):
            next_start -= 1

        if next_start <= start:
            next_start = end - overlap

        start = next_start

    return chunks


if __name__ == "__main__":

    with INPUT_PATH.open("r", encoding="utf-8") as file:
        pages = json.load(file)

    all_chunks = []

    for page in pages:

        all_chunks.extend(
            chunk_text(
                text=page["cleaned_text"],
                source=page["source"],
                page_number=page["page_number"],
                chunk_size=CHUNK_SIZE,
                overlap=CHUNK_OVERLAP
            )
        )

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:

        json.dump(
            [chunk.model_dump() for chunk in all_chunks],
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\n--- Boundary Chunking Summary ---")
    print(f"Total pages: {len(pages)}")
    print(f"Total chunks: {len(all_chunks)}")

    print(
        f"Average chunk length: "
        f"{sum(len(c.text) for c in all_chunks) / len(all_chunks):.2f}"
    )

    print("\n--- Sample Chunks from PDF Page 5 ---")

    for chunk in all_chunks:

        if chunk.page_number == 5:

            print(f"\nChunk ID: {chunk.chunk_id}")
            print(f"Start index: {chunk.start_index}")
            print(f"End index: {chunk.end_index}")
            print(chunk.text)

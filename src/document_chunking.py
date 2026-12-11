import json
from pathlib import Path

from pydantic import BaseModel, ConfigDict


PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_cleaned_pages.json"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_chunks.json"
)

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


class DocumentChunk(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    chunk_id: str
    source: str
    page_number: int
    start_index: int
    end_index: int
    text: str


def chunk_text(
    text: str,
    source: str,
    page_number: int,
    chunk_size: int = 1000,
    overlap: int = 200
) -> list[DocumentChunk]:

    if not 0 <= overlap < chunk_size:
        raise ValueError(
            "Overlap must be non-negative "
            "and smaller than chunk size."
        )

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        chunk = DocumentChunk(
            chunk_id=f"{source}_p{page_number}_c{len(chunks) + 1}",
            source=source,
            page_number=page_number,
            start_index=start,
            end_index=end,
            text=text[start:end]
        )

        chunks.append(chunk)

        if end == len(text):
            break

        start = end - overlap

    return chunks


if __name__ == "__main__":

    with INPUT_PATH.open("r", encoding="utf-8") as file:
        pages = json.load(file)

    all_chunks = []

    for page in pages:

        chunks = chunk_text(
            text=page["cleaned_text"],
            source=page["source"],
            page_number=page["page_number"],
            chunk_size=CHUNK_SIZE,
            overlap=CHUNK_OVERLAP
        )

        all_chunks.extend(chunks)

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:

        json.dump(
            [chunk.model_dump() for chunk in all_chunks],
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\n--- Chunking Summary ---")
    print(f"Total pages: {len(pages)}")
    print(f"Total chunks: {len(all_chunks)}")
    print(f"Chunk size: {CHUNK_SIZE}")
    print(f"Chunk overlap: {CHUNK_OVERLAP}")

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

    print(f"\nOutput saved to: {OUTPUT_PATH}")

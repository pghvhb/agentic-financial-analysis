import json
import re
from pathlib import Path

from document_ingestion import DocumentPage


PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_pages.json"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_cleaned_pages.json"
)


def clean_text(text: str) -> str:

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Replace non-breaking spaces
    text = text.replace("\u00a0", " ")

    # Remove known publishing artifact
    text = text.replace(
        "Ent_HNW_NRG_Col_Bleed_NoMask_CMYK",
        ""
    )

    # Normalize consecutive horizontal whitespace
    text = re.sub(r"[ \t]+", " ", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def load_pages(input_path: Path) -> list[DocumentPage]:

    with input_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return [
        DocumentPage.model_validate(page)
        for page in data
    ]


if __name__ == "__main__":

    pages = load_pages(INPUT_PATH)

    cleaned_pages = []

    for page in pages:

        cleaned_pages.append({
            "source": page.source,
            "page_number": page.page_number,
            "cleaned_text": clean_text(page.plain_text)
        })

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:

        json.dump(
            cleaned_pages,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\n--- Preprocessing Summary ---")

    print(f"Pages processed: {len(cleaned_pages)}")

    print(
        f"Original characters: "
        f"{sum(len(p.plain_text) for p in pages):,}"
    )

    print(
        f"Cleaned characters: "
        f"{sum(len(p['cleaned_text']) for p in cleaned_pages):,}"
    )

    print("\n--- Original Page 1 ---")
    print(pages[0].plain_text)

    print("\n--- Cleaned Page 1 ---")
    print(cleaned_pages[0]["cleaned_text"])

    print(f"\nOutput saved to: {OUTPUT_PATH}")

import json
from pathlib import Path

from pypdf import PdfReader
from pydantic import BaseModel, ConfigDict


PROJECT_ROOT = Path(__file__).resolve().parent.parent

PDF_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_annual_report.pdf"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "rbc_2025_pages.json"
)


class DocumentPage(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    source: str
    page_number: int
    plain_text: str
    layout_text: str


def extract_document(pdf_path: Path) -> list[DocumentPage]:

    reader = PdfReader(pdf_path)
    pages = []

    for page_number, page in enumerate(
        reader.pages,
        start=1
    ):

        document_page = DocumentPage(
            source=pdf_path.name,
            page_number=page_number,
            plain_text=page.extract_text(),
            layout_text=page.extract_text(
                extraction_mode="layout"
            )
        )

        pages.append(document_page)

    return pages


def save_pages(
    pages: list[DocumentPage],
    output_path: Path
) -> None:

    data = [page.model_dump() for page in pages]

    with output_path.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=2,
            ensure_ascii=False
        )


if __name__ == "__main__":

    pages = extract_document(PDF_PATH)

    save_pages(pages, OUTPUT_PATH)

    empty_pages = [
        page.page_number
        for page in pages
        if not page.plain_text.strip()
    ]

    print("\n--- Ingestion Summary ---")
    print(f"Total pages: {len(pages)}")

    print(
        f"Plain text characters: "
        f"{sum(len(p.plain_text) for p in pages):,}"
    )

    print(
        f"Layout text characters: "
        f"{sum(len(p.layout_text) for p in pages):,}"
    )

    print(f"Empty pages: {empty_pages}")
    print(f"Output saved to: {OUTPUT_PATH}")

    print("\n--- Sample Page Metadata ---")
    print(f"Source: {pages[4].source}")
    print(f"PDF page: {pages[4].page_number}")

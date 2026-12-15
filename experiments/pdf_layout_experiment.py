from pathlib import Path
from pypdf import PdfReader


PROJECT_ROOT = Path(__file__).resolve().parent.parent

pdf_path = PROJECT_ROOT / "data" / "rbc_2025_annual_report.pdf"

if __name__ == "__main__":
    reader = PdfReader(pdf_path)

    page = reader.pages[4]

    plain_text = page.extract_text()

    layout_text = page.extract_text(
        extraction_mode="layout"
    )

    print("\n--- Plain Text Extraction ---")
    print(plain_text)

    print("\n--- Layout Text Extraction ---")
    print(layout_text)

    print("\n--- Extraction Statistics ---")
    print(f"Plain text characters: {len(plain_text)}")
    print(f"Layout text characters: {len(layout_text)}")

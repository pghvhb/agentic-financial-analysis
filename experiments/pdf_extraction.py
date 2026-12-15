from pathlib import Path
from pypdf import PdfReader


PROJECT_ROOT = Path(__file__).resolve().parent.parent

pdf_path = PROJECT_ROOT / "data" / "rbc_2025_annual_report.pdf"

if __name__ == "__main__":
    reader = PdfReader(pdf_path)

    print("\n--- Document Information ---")
    print(f"Filename: {pdf_path.name}")
    print(f"Total pages: {len(reader.pages)}")

    print("\n--- Document Metadata ---")
    print(reader.metadata)

    print("\n--- Extracted Text ---")

    for page_number, page in enumerate(reader.pages[:5], start=1):

        text = page.extract_text()

        print(f"\n--- PDF Page {page_number} ---")
        print(text)
        print(f"\nCharacter count: {len(text)}")

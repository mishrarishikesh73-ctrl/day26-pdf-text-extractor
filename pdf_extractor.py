
from pypdf import PdfReader
import os


def extract_text():

    print("\n====== PDF TEXT EXTRACTOR ======")

    pdf_path = input("Enter PDF file path: ").strip().strip('"')

    if not os.path.isfile(pdf_path):
        print("PDF file not found!")
        return

    if not pdf_path.lower().endswith(".pdf"):
        print("Please select a PDF file!")
        return

    try:
        reader = PdfReader(pdf_path)

        if reader.is_encrypted:
            print("This PDF is encrypted!")
            return

        extracted_text = ""

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            extracted_text += f"\n--- Page {page_number} ---\n{text}\n"

        os.makedirs("output", exist_ok=True)

        filename = os.path.splitext(
            os.path.basename(pdf_path)
        )[0]

        output_path = os.path.join(
            "output", filename + ".txt"
        )

        with open(output_path, "w", encoding="utf-8") as file:
            file.write(extracted_text)

        print("\nText extracted successfully!")
        print("Total Pages:", len(reader.pages))
        print("Extracted Characters:", len(extracted_text))
        print("Saved At:", os.path.abspath(output_path))

    except Exception as error:
        print("Error:", error)


extract_text()

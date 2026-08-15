from pypdf import PdfReader, PdfWriter
import os

def split_pdf(input_pdf, output_folder, pages_per_file):
    os.makedirs(output_folder, exist_ok=True)

    reader = PdfReader(input_pdf)
    total_pages = len(reader.pages)

    for start in range(0, total_pages, pages_per_file):
        writer = PdfWriter()

        end = min(start + pages_per_file, total_pages)

        for page in range(start, end):
            writer.add_page(reader.pages[page])

        output_file = os.path.join(
            output_folder,
            f"part_{start + 1}_to_{end}.pdf"
        )

        with open(output_file, "wb") as f:
            writer.write(f)

        print(f"Created: {output_file}")

# Example

script_dir = os.path.dirname(os.path.abspath(__file__))
pdf_file = os.path.join(script_dir, "fees101.pdf")
output_dir = os.path.join(script_dir, "output")

split_pdf(pdf_file, output_dir, 5)
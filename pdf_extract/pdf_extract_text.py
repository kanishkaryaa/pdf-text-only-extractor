import sys
import pdfplumber

def extract_text_from_pages(pdf_path, output_path, page_numbers):

    all_text = []

    #Open the PDF safely
    with pdfplumber.open(pdf_path) as pdf:
        total_pages = len(pdf.pages)

    #validating the page numbers
        for num in page_numbers:
            if num < 1 or num > total_pages:
                print(f"Skipping invalid page number: {num} (PDF has {total_pages} pages)")
                continue

    #Since pdfplumber uses a 0 based indexing
        page = pdf.pages[num-1]
        text = page.extract_text() or ""
        all_text.append(text.strip())

    result = "\n\n".join(all_text)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result)

    print(f"Text extracte successfully to {output_path}.")

'''This line of code ensures the script runs only when you execute the
script directly not when it's imported as a module in another script'''

if __name__ == "__main__":

    # Expect at least 3 arguments: script, input PDF, output TXT, and pages
    if len(sys.argv) < 4:
        print("Usage: python extract_pdf_text.py <input.pdf> <output.txt> <page1> [<page2> ...]")
        sys.exit(1)

    input_pdf = sys.argv[1]
    output_txt = sys.argv[2]
    pages = [int(p) for p in sys.argv[3:]]

    extract_text_from_pages(input_pdf, output_txt, pages)
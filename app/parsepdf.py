import PyPDF2 as pypdf2
import logging

def parse_pdf(file) -> str:
    """
    Function to read a PDF file and extract text using PyPDF2.
    Returns empty string if extraction fails.
    """
    print("Parsing PDF file...")
    try:
        reader = pypdf2.PdfReader(file)
        text = ""
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
        return text.strip()
    except Exception as e:
        logging.error(f"Error parsing PDF: {e}")
        return ""
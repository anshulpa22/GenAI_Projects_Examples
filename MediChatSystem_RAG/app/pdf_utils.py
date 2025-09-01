# This utility helps to read PDF Files
from pypdf import PdfReader
from typing import List, Optional
from io import BytesIO


def extract_text_from_pdf(file):
    """
    Extracts text from a PDF file.

    Args:
        file (BytesIO): A BytesIO object containing the PDF file data.

    Returns:
        List[str]: A list of strings, each representing the text from a page in the PDF.
    """
    reader = PdfReader(file)
    text = ''
    for page in reader.pages:
        text = text + page.extract_text() or ''
    return text
import pdfplumber


def extract_text_from_pdf(filepath):
    """
    Reads a PDF file and extracts all text content from every page.
    Returns a tuple: (success: bool, text_or_error: str)
    """
    try:
        full_text = ""

        with pdfplumber.open(filepath) as pdf:
            if len(pdf.pages) == 0:
                return False, "The PDF has no pages."

            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    full_text += page_text + "\n"

        if not full_text.strip():
            return False, "Could not extract any text. The PDF might be a scanned image without selectable text."

        return True, full_text.strip()

    except Exception as e:
        return False, f"Failed to read PDF: {str(e)}"
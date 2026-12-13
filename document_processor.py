from pypdf import PdfReader
from io import BytesIO


def extract_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    # Extract text from PDF
    if file_name.endswith(".pdf"):

        pdf_reader = PdfReader(
            BytesIO(uploaded_file.getvalue())
        )

        extracted_pages = []

        for page in pdf_reader.pages:

            page_text = page.extract_text()

            if page_text:
                extracted_pages.append(page_text)

        return "\n".join(extracted_pages)

    # Extract text from TXT
    elif file_name.endswith(".txt"):

        return uploaded_file.getvalue().decode(
            "utf-8",
            errors="replace"
        )

    else:
        raise ValueError(
            "Unsupported file format. Please upload PDF or TXT."
        )
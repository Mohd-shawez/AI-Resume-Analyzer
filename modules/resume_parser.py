
import fitz
from docx import Document
from io import BytesIO

from google import genai
from google.genai import types

from config import GEMINI_API_KEY, GEMINI_MODEL


def extract_pdf_text(file):
    try:
        pdf = fitz.open(
            stream=file.read(),
            filetype="pdf"
        )

        text = ""

        for page in pdf:
            text += page.get_text() + "\n"

        pdf.close()

        if not text.strip():
            raise ValueError(
                "No readable text found in PDF."
            )

        return text.strip()

    except Exception as e:
        raise ValueError(f"PDF extraction failed: {e}")


def extract_docx_text(file):
    try:
        document = Document(BytesIO(file.read()))

        paragraphs = [
            p.text for p in document.paragraphs
            if p.text.strip()
        ]

        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        paragraphs.append(cell.text)

        text = "\n".join(paragraphs)

        if not text.strip():
            raise ValueError("No readable text in DOCX.")

        return text.strip()

    except Exception as e:
        raise ValueError(f"DOCX extraction failed: {e}")


def extract_image_text(file):
    """Extract resume information from an image using Gemini."""

    if not GEMINI_API_KEY:
        raise ValueError("Gemini API key is missing.")

    mime_types = {
        "jpg": "image/jpeg",
        "jpeg": "image/jpeg",
        "png": "image/png",
        "webp": "image/webp"
    }

    extension = file.name.lower().split(".")[-1]
    mime_type = mime_types.get(extension)

    if not mime_type:
        raise ValueError("Unsupported image format.")

    image_bytes = file.read()

    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = """
    You are a professional resume text extraction system.

    Carefully read the uploaded resume image.

    Extract all visible information, including:

    1. Candidate name and contact details
    2. Professional summary
    3. Education
    4. Work experience
    5. Technical skills
    6. Projects
    7. Certifications
    8. Achievements

    Preserve important dates, names and technical terms.

    Do not invent missing information.
    Do not summarize the resume.
    Return the extracted resume as structured plain text.
    """

    image_part = types.Part.from_bytes(
        data=image_bytes,
        mime_type=mime_type
    )

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=[prompt, image_part],
        config=types.GenerateContentConfig(
            temperature=0.1,
            max_output_tokens=4000
        )
    )

    extracted_text = response.text

    if not extracted_text or not extracted_text.strip():
        raise ValueError(
            "Could not extract readable text from image."
        )

    return extracted_text.strip()


def extract_resume_text(file):

    extension = file.name.lower().split(".")[-1]

    if extension == "pdf":
        return extract_pdf_text(file)

    elif extension == "docx":
        return extract_docx_text(file)

    elif extension in ["jpg", "jpeg", "png", "webp"]:
        return extract_image_text(file)

    else:
        raise ValueError(
            "Supported formats: PDF, DOCX, JPG, JPEG, PNG and WEBP."
        )

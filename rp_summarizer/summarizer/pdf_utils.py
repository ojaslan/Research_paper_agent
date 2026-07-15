import os
import pdfplumber
from io import BytesIO

try:
    from langchain_groq import ChatGroq
except ImportError:
    ChatGroq = None


def extract_text(file_bytes):
    text = ""

    with pdfplumber.open(BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return text


def generate_summary(text):
    if not text.strip():
        return "No text found in PDF."

    if ChatGroq is None:
        return "AI model not configured."

    groq_key = os.getenv("GROQ_API_KEY")

    if not groq_key:
        return "GROQ_API_KEY not set."

    try:
        llm = ChatGroq(
            api_key=groq_key,
            model="llama-3.1-8b-instant",
            temperature=0.3
        )

        prompt = f"""
Summarize this research paper into:

1. Title
2. Abstract
3. Methodology
4. Results
5. Conclusion

Paper:
{text[:8000]}
"""

        response = llm.invoke(prompt)
        return response.content.strip()

    except Exception as e:
        return f"Error generating summary: {str(e)}"


def run_rp_summarizer(file):
    try:
        file_bytes = file.read()
        text = extract_text(file_bytes)
        summary = generate_summary(text)

        return {
            "summary": summary,
            "tables": 0,
            "images": 0,
            "docx_file": ""
        }

    except Exception as e:
        return {
            "summary": f"Error processing PDF: {str(e)}",
            "tables": 0,
            "images": 0,
            "docx_file": ""
        }

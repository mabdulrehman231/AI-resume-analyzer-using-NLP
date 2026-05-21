from PyPDF2 import PdfReader
import docx

def extract_resume_text(uploaded_file):
    text = ""

    if uploaded_file.name.endswith(".pdf"):
        pdf = PdfReader(uploaded_file)

        for page in pdf.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted + " "

    elif uploaded_file.name.endswith(".docx"):
        doc = docx.Document(uploaded_file)

        for para in doc.paragraphs:
            text += para.text + " "

    return text.lower()
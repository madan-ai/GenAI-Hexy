
from typing import Union
from io import BytesIO
import os

def _read_txt(data: bytes) -> str:
    return data.decode("utf-8", errors="ignore")

def _read_pdf(data: bytes) -> str:
    try:
        from pdfminer.high_level import extract_text
        bio = BytesIO(data)
        return extract_text(bio)
    except Exception:
        return ""

def _read_docx(data: bytes) -> str:
    try:
        import docx  # python-docx
        bio = BytesIO(data)
        with open("_tmp_upload.docx", "wb") as f:
            f.write(bio.getvalue())
        doc = docx.Document("_tmp_upload.docx")
        os.remove("_tmp_upload.docx")
        return "\n".join(p.text for p in doc.paragraphs)
    except Exception:
        return ""

def extract_text_from_bytes(filename: str, data: bytes) -> str:
    ext = os.path.splitext(filename)[1].lower()
    if ext in [".txt", ""]:
        return _read_txt(data)
    elif ext == ".pdf":
        return _read_pdf(data)
    elif ext == ".docx":
        return _read_docx(data)
    else:
        # Unknown file types treated as raw text
        try:
            return data.decode("utf-8", errors="ignore")
        except Exception:
            return ""

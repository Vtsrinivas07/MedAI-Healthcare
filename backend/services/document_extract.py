"""
Extract plain text from uploaded documents (PDF, DOCX, TXT) for chat / parsing.
Falls back to Gemini vision OCR for scanned/image-only PDFs.
"""

from __future__ import annotations

import io
import logging
import zipfile
from typing import Optional, Tuple

logger = logging.getLogger(__name__)

MAX_EXTRACT_CHARS = 48_000


def _truncate(text: str) -> str:
    text = text.strip()
    if len(text) > MAX_EXTRACT_CHARS:
        return text[:MAX_EXTRACT_CHARS] + "\n\n[…truncated for length…]"
    return text


def _extract_pdf(raw: bytes) -> str:
    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(raw))
    parts: list[str] = []
    for page in reader.pages:
        t = page.extract_text()
        if t:
            parts.append(t)
    return "\n".join(parts).strip()


async def _ocr_pdf_with_gemini(raw: bytes) -> str:
    """Render each PDF page as an image and OCR with Gemini vision."""
    try:
        import fitz  # PyMuPDF
    except ImportError:
        logger.warning("PyMuPDF not installed — cannot OCR scanned PDF. Run: pip install pymupdf")
        return ""

    try:
        import sys, os
        # Ensure backend root is on path for the import
        _backend_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if _backend_root not in sys.path:
            sys.path.insert(0, _backend_root)

        from services.ai_service import AIService
        ai = AIService()
        if ai.provider != "gemini" or not ai.model:
            return ""

        doc = fitz.open(stream=raw, filetype="pdf")
        all_text: list[str] = []

        for page_num in range(min(len(doc), 6)):  # limit to first 6 pages
            page = doc[page_num]
            # Render at 150 DPI (good balance of quality vs size)
            mat = fitz.Matrix(150 / 72, 150 / 72)
            pix = page.get_pixmap(matrix=mat, colorspace=fitz.csRGB)
            img_bytes = pix.tobytes("png")  # PNG is lossless and PIL handles it reliably
            if not img_bytes or len(img_bytes) < 100:
                continue
            text = await ai.extract_text_from_image(img_bytes, "image/png")
            if text and not text.startswith("[Image text extraction failed"):
                all_text.append(f"[Page {page_num + 1}]\n{text}")

        doc.close()
        return "\n\n".join(all_text).strip()
    except Exception as exc:
        logger.warning("PDF OCR via Gemini failed: %s", exc)
        return ""


def _extract_docx(raw: bytes) -> str:
    import docx

    document = docx.Document(io.BytesIO(raw))
    return "\n".join(p.text for p in document.paragraphs if p.text).strip()


def extract_document_text(
    filename: Optional[str],
    content_type: Optional[str],
    raw: bytes,
) -> Tuple[str, str]:
    """
    Synchronous extraction — returns (text, warning_message).
    For scanned PDFs use extract_document_text_async instead.
    """
    if not raw:
        return "", "The file was empty."

    name = (filename or "").lower()
    ctype = (content_type or "").lower()

    try:
        if "text/plain" in ctype or name.endswith(".txt"):
            text = raw.decode("utf-8", errors="replace")
            return _truncate(text), ""

        if "pdf" in ctype or name.endswith(".pdf"):
            text = _extract_pdf(raw)
            if not text:
                # Signal caller to try async OCR
                return "", "__SCANNED_PDF__"
            return _truncate(text), ""

        if (
            "wordprocessingml" in ctype
            or name.endswith(".docx")
        ):
            if not zipfile.is_zipfile(io.BytesIO(raw)):
                return "", "This does not look like a valid .docx file."
            text = _extract_docx(raw)
            if not text:
                return "", "The Word document had no readable paragraphs."
            return _truncate(text), ""

        if name.endswith(".doc") and "word" in ctype:
            return (
                "",
                "Legacy .doc format is not supported. Please save as .docx or PDF and upload again.",
            )

    except Exception as exc:
        logger.exception("Document extraction failed: %s", exc)
        return "", f"Could not read this file: {exc}"

    return "", f"Unsupported file type ({content_type or 'unknown'}). Use PDF, DOCX, or TXT."


async def extract_document_text_async(
    filename: Optional[str],
    content_type: Optional[str],
    raw: bytes,
) -> Tuple[str, str]:
    """
    Async version — tries pypdf first, falls back to Gemini OCR for scanned PDFs.
    """
    text, note = extract_document_text(filename, content_type, raw)

    if note == "__SCANNED_PDF__":
        # Try Gemini vision OCR on the scanned PDF pages
        ocr_text = await _ocr_pdf_with_gemini(raw)
        if ocr_text:
            return _truncate(ocr_text), ""
        return "", (
            "No text could be read from this PDF. It appears to be a scanned image. "
            "Gemini OCR was attempted but could not extract text — "
            "check your GEMINI_API_KEY or try uploading a clearer scan."
        )

    return text, note

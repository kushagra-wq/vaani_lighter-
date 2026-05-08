from pathlib import Path
import json

from docx import Document
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = Path(r"C:\Users\lokes\Downloads")
OUT = ROOT / "outputs" / "internship_report_artifacts" / "scratch"
OUT.mkdir(parents=True, exist_ok=True)

SOURCES = {
    "khushi_final_report": DOWNLOADS / "Final Internship Project Report - Khushi Pandya.docx",
    "kushagra_mid_sem_report": DOWNLOADS / "Mid_Sem_Internship_Report_Kushagra_Tiwari.docx",
    "thesis_finalization_pdf": DOWNLOADS / "Finalization of Thesis Title---.pdf.pdf",
}


def docx_text(path: Path) -> dict:
    doc = Document(path)
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    tables = []
    for table in doc.tables:
        rows = []
        for row in table.rows:
            rows.append([cell.text.strip() for cell in row.cells])
        if rows:
            tables.append(rows)
    return {"paragraphs": paragraphs, "tables": tables}


def pdf_text(path: Path) -> dict:
    reader = PdfReader(str(path))
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages.append({"page": i, "text": text.strip()})
    return {"pages": pages}


def main():
    extracted = {}
    for key, path in SOURCES.items():
        if path.suffix.lower() == ".docx":
            extracted[key] = docx_text(path)
        else:
            extracted[key] = pdf_text(path)
    (OUT / "extracted_sources.json").write_text(
        json.dumps(extracted, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    summary = {}
    for key, data in extracted.items():
        if "paragraphs" in data:
            summary[key] = {
                "paragraph_count": len(data["paragraphs"]),
                "table_count": len(data["tables"]),
                "first_paragraphs": data["paragraphs"][:12],
            }
        else:
            summary[key] = {
                "page_count": len(data["pages"]),
                "first_pages": [
                    {"page": p["page"], "text": p["text"][:1200]} for p in data["pages"][:6]
                ],
            }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

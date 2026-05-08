from pathlib import Path
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "internship_report_artifacts" / "scratch"
OUT.mkdir(parents=True, exist_ok=True)

FILES = [
    Path(r"C:\Users\lokes\Downloads\Uttaran_Nayak_Internship_Report_ARTPARK_IISc.pdf"),
    Path(r"C:\Users\lokes\Downloads\Uttaran_Nayak_Finalization_Sheets.pdf"),
]

for path in FILES:
    reader = PdfReader(str(path))
    blocks = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        blocks.append(f"\n\n--- PAGE {i} ---\n{text}")
    out = OUT / f"{path.stem}_extracted.txt"
    out.write_text("\n".join(blocks), encoding="utf-8")
    print(f"{path.name}: {len(reader.pages)} pages -> {out}")

from pathlib import Path
from PIL import Image, ImageDraw
from reportlab.lib.pagesizes import landscape
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
PREVIEWS = ROOT / "outputs" / "internship_report_artifacts" / "scratch" / "blueprint_style_previews"
FINAL = ROOT / "outputs" / "internship_report_artifacts" / "final"
PDF = FINAL / "Kushagra_Tiwari_Project_Vaani_Digital_Blueprint_Finalization_Sheets.pdf"
CONTACT = ROOT / "outputs" / "internship_report_artifacts" / "scratch" / "blueprint_style_contact_sheet.png"

paths = sorted(PREVIEWS.glob("slide-*.png"))
imgs = [Image.open(p).convert("RGB") for p in paths]
if imgs:
    w, h = imgs[0].size
    c = canvas.Canvas(str(PDF), pagesize=(w, h))
    for p in paths:
        c.drawImage(ImageReader(str(p)), 0, 0, width=w, height=h)
        c.showPage()
    c.save()

tiles = []
for p, img in zip(paths, imgs):
    thumb = img.copy()
    thumb.thumbnail((330, 184))
    tile = Image.new("RGB", (350, 220), "white")
    tile.paste(thumb, (10, 10))
    d = ImageDraw.Draw(tile)
    d.text((10, 198), p.stem, fill=(0, 0, 0))
    tiles.append(tile)

cols = 3
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 350, rows * 220), (240, 244, 243))
for i, tile in enumerate(tiles):
    sheet.paste(tile, ((i % cols) * 350, (i // cols) * 220))
sheet.save(CONTACT)
print(PDF)
print(CONTACT)

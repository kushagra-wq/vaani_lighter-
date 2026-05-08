from pathlib import Path
from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "outputs" / "internship_report_artifacts" / "scratch" / "blueprint_media"
OUT = ROOT / "outputs" / "internship_report_artifacts" / "scratch" / "blueprint_contact_sheet.png"

imgs = []
for path in sorted(SRC.glob("image*.png"), key=lambda p: int(p.stem.replace("image", ""))):
    img = Image.open(path).convert("RGB")
    img.thumbnail((330, 184))
    tile = Image.new("RGB", (350, 220), "white")
    tile.paste(img, (10, 10))
    d = ImageDraw.Draw(tile)
    d.text((10, 198), path.stem, fill=(0, 0, 0))
    imgs.append(tile)

cols = 3
rows = (len(imgs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 350, rows * 220), (240, 244, 243))
for i, tile in enumerate(imgs):
    sheet.paste(tile, ((i % cols) * 350, (i // cols) * 220))
sheet.save(OUT)
print(OUT)

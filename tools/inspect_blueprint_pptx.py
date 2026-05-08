from pathlib import Path
import zipfile
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
SRC = Path(r"C:\Users\lokes\Downloads\Project_Vaani_Digital_Blueprint.pptx")
OUT = ROOT / "outputs" / "internship_report_artifacts" / "scratch" / "blueprint_media"
OUT.mkdir(parents=True, exist_ok=True)

with zipfile.ZipFile(SRC) as z:
    media = [n for n in z.namelist() if n.startswith("ppt/media/")]
    print(f"media files: {len(media)}")
    for name in media:
        target = OUT / Path(name).name
        target.write_bytes(z.read(name))
        try:
            with Image.open(target) as img:
                print(f"{target.name}: {img.size}")
        except Exception as exc:
            print(f"{target.name}: {exc}")
print(OUT)

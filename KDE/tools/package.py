"""Build the KDE download from the files in the KDE directory."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[1]
files = (
    "snow.py", "snow_model.py", "requirements.txt", "Tree-illustrated.svg",
    "Santa-sleigh.svg", "Tree.png", "Red_bobble.png", "Green_bobble.png",
    "Blue_bobble.png", "README.md",
)
with ZipFile(root / "Snow-KDE.zip", "w", ZIP_DEFLATED) as archive:
    for name in files:
        archive.write(root / name, f"Snow-KDE/{name}")
    archive.write(root.parent / "LICENSE", "Snow-KDE/LICENSE")
print(root / "Snow-KDE.zip")

"""Build an installable GNOME Shell extension archive."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
destination = root / "snow@bigpotato55.zip"
with ZipFile(destination, "w", ZIP_DEFLATED) as archive:
    for name in ("metadata.json", "extension.js", "scene.js"):
        archive.write(root / name, name)
    for asset in sorted((root / "assets").glob("*.png")):
        archive.write(asset, f"assets/{asset.name}")
print(destination)

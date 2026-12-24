"""Build the separate KDE and GNOME downloads from the current source files."""
from pathlib import Path
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[1]
downloads = root / "downloads"
downloads.mkdir(exist_ok=True)
kde_files = (
    "snow.py", "snow_model.py", "requirements.txt", "Tree-illustrated.svg", "Santa-sleigh.svg",
    "Tree.png", "Red_bobble.png", "Green_bobble.png", "Blue_bobble.png", "LICENSE",
)
with ZipFile(downloads / "Snow-KDE.zip", "w", ZIP_DEFLATED) as archive:
    for name in kde_files:
        archive.write(root / name, f"Snow-KDE/{name}")

subprocess.run([sys.executable, str(root / "gnome/package.py")], check=True)
(downloads / "Snow-GNOME.zip").write_bytes(
    (root / "gnome/snow@bigpotato55.zip").read_bytes()
)
print(f"Downloads built in {downloads}")

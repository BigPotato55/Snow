"""Build the PNG sprites bundled with the extension using the Qt edition's art."""
import os
from pathlib import Path
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QPixmap, QPainter, QImage
from PySide6.QtCore import Qt
from PySide6.QtSvg import QSvgRenderer

root = Path(__file__).resolve().parents[1] / "KDE"
out = Path(__file__).resolve().parent / "assets"
app = QApplication([])
out.mkdir(exist_ok=True)
for source, name, width, height in [
    ("Tree-illustrated.svg", "tree.png", 500, 500),
    ("Santa-sleigh.svg", "sleigh.png", 600, 200),
]:
    renderer = QSvgRenderer(str(root / source))
    if not renderer.isValid():
        raise ValueError(f"Invalid SVG: {source}")
    image = QImage(width, height, QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    renderer.render(painter)
    painter.end()
    if not image.save(str(out / name)):
        raise OSError(name)
for color in ("Red", "Green", "Blue"):
    image = QPixmap(str(root / f"{color}_bobble.png"))
    if image.isNull() or not image.scaled(100, 100, Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation).save(str(out / f"{color.lower()}.png")):
        raise OSError(color)

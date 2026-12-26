"""A transparent, animated desktop snow overlay."""

import argparse
import math
from pathlib import Path
import sys
import time

from PySide6.QtCore import QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QApplication, QWidget

from snow_model import SnowScene
from kwin_rule import ensure_kwin_rule


ASSETS = Path(__file__).resolve().parent
TREE_ASSET = ASSETS / "Tree-illustrated.svg"


def load_sleigh_image():
    renderer = QSvgRenderer(str(ASSETS / "Santa-sleigh.svg"))
    if not renderer.isValid():
        return QPixmap()
    image = QPixmap(600, 200)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    renderer.render(painter)
    painter.end()
    return image


def load_tree_image():
    """Rasterize the vector once, keeping the transparent background."""
    renderer = QSvgRenderer(str(TREE_ASSET))
    if not renderer.isValid():
        return QPixmap(str(ASSETS / "Tree.png"))
    image = QPixmap(500, 500)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    renderer.render(painter)
    painter.end()
    return image


class SnowWidget(QWidget):
    def __init__(self, flakes=100, fps=60, decorations=True, seed=None):
        super().__init__()
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.WindowTransparentForInput
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowTitle("Snow Overlay")
        screen = QApplication.primaryScreen()
        if screen is None:
            raise RuntimeError("No desktop screen is available.")
        self.setGeometry(screen.geometry())
        self.scene = SnowScene(self.width(), self.height(), flakes, decorations, seed)
        self.tree_image = load_tree_image() if decorations else QPixmap()
        self.sleigh_image = load_sleigh_image() if decorations else QPixmap()
        self.bobble_images = {
            color: QPixmap(str(ASSETS / f"{color.title()}_bobble.png"))
            for color in ("red", "green", "blue")
        } if decorations else {}
        self.last_frame = time.monotonic()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_snow)
        self.timer.start(round(1000 / fps))
        self.show()

    def resizeEvent(self, event):
        if hasattr(self, "scene"):
            self.scene.resize(event.size().width(), event.size().height())
        super().resizeEvent(event)

    def update_snow(self):
        now = time.monotonic()
        self.scene.advance(now - self.last_frame)
        self.last_frame = now
        self.update()

    @staticmethod
    def draw_image(painter, pixmap, x, y, scale, centered_at_bottom=False):
        if pixmap.isNull():
            return
        width, height = pixmap.width() * scale, pixmap.height() * scale
        target = QRectF(x - width / 2, y - height if centered_at_bottom else y,
                        width, height)
        painter.drawPixmap(target, pixmap, QRectF(pixmap.rect()))

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        painter.fillRect(self.rect(), Qt.GlobalColor.transparent)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        if self.scene.sleigh:
            sleigh = self.scene.sleigh
            target = QRectF(sleigh.x, sleigh.y + math.sin(sleigh.elapsed * 3) * 7,
                            sleigh.width, sleigh.width / 3)
            if not self.sleigh_image.isNull():
                painter.drawPixmap(target, self.sleigh_image, QRectF(self.sleigh_image.rect()))
        for bobble in self.scene.bobbles:
            self.draw_image(painter, self.bobble_images[bobble.color],
                            bobble.x, bobble.y, bobble.scale)
        for tree in self.scene.trees:
            if tree.visible:
                self.draw_image(painter, self.tree_image, tree.x, tree.y,
                                tree.scale, centered_at_bottom=True)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(255, 255, 255, 204))
        for flake in self.scene.flakes:
            painter.drawEllipse(QRectF(flake.x - flake.size, flake.y - flake.size,
                                       flake.size * 2, flake.size * 2))
        painter.end()


def bounded_int(low, high):
    def parse(value):
        number = int(value)
        if not low <= number <= high:
            raise argparse.ArgumentTypeError(f"must be between {low} and {high}")
        return number
    return parse


def main():
    parser = argparse.ArgumentParser(description="Show a desktop snow overlay.")
    parser.add_argument("--flakes", type=bounded_int(0, 2000), default=100,
                        help="number of snowflakes (default: 100)")
    parser.add_argument("--fps", type=bounded_int(15, 120), default=60,
                        help="target frame rate (default: 60)")
    parser.add_argument("--no-decorations", action="store_true",
                        help="hide trees and falling ornaments")
    parser.add_argument("--seed", type=int, help="repeatable initial arrangement")
    parser.add_argument("--no-kwin-rule", action="store_true",
                        help="do not create a KDE keep-above window rule")
    args = parser.parse_args()
    app = QApplication([sys.argv[0]])
    app.setApplicationName("snow-desktop")
    app.setDesktopFileName("snow-desktop")
    if not args.no_kwin_rule:
        ensure_kwin_rule()
    app.setWindowIcon(QIcon(load_tree_image()))
    try:
        window = SnowWidget(args.flakes, args.fps, not args.no_decorations, args.seed)
    except RuntimeError as error:
        print(error, file=sys.stderr)
        return 1
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())

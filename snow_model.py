"""Time-based animation state for the desktop snow overlay."""

from dataclasses import dataclass
import math
import random


@dataclass
class Flake:
    x: float
    y: float
    size: float
    speed: float
    phase: float


@dataclass
class Tree:
    x: float
    y: float
    scale: float
    visible: bool = True


@dataclass
class Bobble:
    color: str
    x: float
    y: float
    speed: float
    scale: float


class SnowScene:
    """Maintain particles in logical screen pixels and advance them in seconds."""

    def __init__(self, width, height, count=100, decorations=True, seed=None):
        self.width = max(1, width)
        self.height = max(1, height)
        self.random = random.Random(seed)
        self.decorations = decorations
        self.flakes = [
            Flake(self.random.uniform(0, self.width),
                  self.random.uniform(-self.height, 0),
                  self.random.uniform(2, 5),
                  self.random.uniform(60, 180),
                  self.random.uniform(0, 100))
            for _ in range(count)
        ]
        self.trees = [
            Tree(self.random.uniform(0, self.width),
                 max(0, self.height - self.random.randint(50, 200)),
                 self.random.uniform(0.15, 0.35))
            for _ in range(5 if decorations else 0)
        ]
        self.bobbles = []

    def resize(self, width, height):
        width, height = max(1, width), max(1, height)
        sx, sy = width / self.width, height / self.height
        for item in [*self.flakes, *self.trees, *self.bobbles]:
            item.x *= sx
            item.y *= sy
        self.width, self.height = width, height

    def advance(self, seconds):
        # Avoid large jumps after the desktop resumes from sleep.
        dt = min(max(seconds, 0), 0.1)
        if not dt:
            return
        for flake in self.flakes:
            flake.y += flake.speed * dt
            flake.x = (flake.x + math.sin(flake.y / 50 + flake.phase) * 30 * dt) % self.width
            if flake.y > self.height + flake.size:
                flake.y = -self.random.uniform(5, 50)
                flake.x = self.random.uniform(0, self.width)

        if not self.decorations:
            return
        if len(self.bobbles) < 4 and self.random.random() < 1 - math.exp(-0.3 * dt):
            self.bobbles.append(Bobble(
                self.random.choice(("red", "green", "blue")),
                self.random.uniform(0, self.width), -50,
                self.random.uniform(180, 360), self.random.uniform(0.1, 0.2)))
        for bobble in self.bobbles:
            bobble.y += bobble.speed * dt
        self.bobbles = [bobble for bobble in self.bobbles if bobble.y < self.height]
        if self.trees and self.random.random() < 1 - math.exp(-0.6 * dt):
            tree = self.random.choice(self.trees)
            tree.visible = not tree.visible

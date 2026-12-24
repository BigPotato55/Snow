"""Generate the overlay's scalable Christmas tree illustration."""
from pathlib import Path
import math
import random


def make_tree():
    rng = random.Random(24)
    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" width="500" height="500" viewBox="0 0 500 500">
<defs>
  <linearGradient id="fir" x1="0" y1="0" x2="1" y2="1">
    <stop stop-color="#55a891"/><stop offset=".48" stop-color="#23745e"/><stop offset="1" stop-color="#123f37"/>
  </linearGradient>
  <linearGradient id="snow" x1="0" y1="0" x2=".2" y2="1">
    <stop stop-color="#ffffff"/><stop offset=".6" stop-color="#e7f6fb"/><stop offset="1" stop-color="#9bc5d8"/>
  </linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
    <stop stop-color="#fff3ac"/><stop offset=".5" stop-color="#ffc85b"/><stop offset="1" stop-color="#bd7627"/>
  </linearGradient>
  <linearGradient id="red" x1="0" y1="0" x2="1" y2="1">
    <stop stop-color="#ffaaa0"/><stop offset=".42" stop-color="#e44747"/><stop offset="1" stop-color="#84253d"/>
  </linearGradient>
  <linearGradient id="blue" x1="0" y1="0" x2="1" y2="1">
    <stop stop-color="#a8f4ff"/><stop offset=".42" stop-color="#37a9ce"/><stop offset="1" stop-color="#225783"/>
  </linearGradient>
</defs>
''']

    def path(d, fill, extra=""):
        parts.append(f'<path d="{d}" fill="{fill}" {extra}/>')

    def circle(x, y, r, fill, extra=""):
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" {extra}/>')

    # A small snowbank and trunk anchor the silhouette.
    path("M65 452 Q91 433 146 438 Q189 425 245 434 Q304 423 361 437 Q425 435 440 453 Q447 467 402 473 Q330 484 248 479 Q157 485 89 472 Q54 465 65 452Z", "url(#snow)")
    path("M228 391 L272 391 L280 451 Q250 462 220 451Z", "#795039")
    path("M239 408 L248 410 L244 450 L232 452Z", "#a7774d")

    # Overlapping boughs, drawn from the bottom upward.
    tiers = [(255, 430, 165), (214, 373, 140), (169, 318, 117),
             (127, 263, 94), (86, 207, 72), (48, 151, 48)]
    for top, bottom, half in tiers:
        center = 250
        span = bottom - top
        left = center - half
        right = center + half
        outline = f"M250 {top} "
        for side in (-1, 1):
            points = []
            for n in range(1, 8):
                t = n / 7
                x = center + side * half * t
                y = top + span * (t ** .82)
                points.append((x, y))
            if side == -1:
                for x, y in points:
                    outline += f"Q{x+side*7:.1f} {y-9:.1f} {x:.1f} {y:.1f} l{-side*12} -3 "
                outline += f"Q{center-half*.45:.1f} {bottom+15} 250 {bottom-1} "
            else:
                outline += f"Q{center+half*.45:.1f} {bottom+15} {right} {bottom} "
                for x, y in reversed(points[:-1]):
                    outline += f"L{x+9:.1f} {y+5:.1f} L{x:.1f} {y-4:.1f} "
                outline += f"L250 {top}Z"
        path(outline, "url(#fir)", 'stroke="#17483c" stroke-width="1.5" stroke-linejoin="round"')

        # Curving branch ribs give the middle of each bough depth.
        for side in (-1, 1):
            for t in (.42, .72, .96):
                end_x = center + side * half * t
                end_y = top + span * (.72 + .26 * t)
                start_x = center + side * half * t * .12
                start_y = top + span * (.43 + .12 * t)
                path(f"M{start_x:.1f} {start_y:.1f} Q{center+side*half*t*.5:.1f} {end_y-8:.1f} {end_x:.1f} {end_y:.1f}",
                     "none", 'stroke="#164c40" stroke-width="3" stroke-linecap="round" opacity=".8"')
                for n in range(2, 6):
                    u = n / 7
                    xx = start_x + (end_x - start_x) * u
                    yy = start_y + (end_y - start_y) * (2*u-u*u)
                    path(f"M{xx-side*6:.1f} {yy-6:.1f} l{side*8} 8 M{xx-side*3:.1f} {yy-2:.1f} l{side*8} -3",
                         "none", 'stroke="#65a88b" stroke-width="1.6" stroke-linecap="round"')

        # Sprays of needles follow the slope of each branch.
        for side in (-1, 1):
            for j in range(3, 10):
                t = j / 11
                x = center + side * half * t
                y = top + span * (t ** .82) + rng.uniform(3, 9)
                length = half * rng.uniform(.11, .19)
                for k in range(3):
                    yy = y + k * 3
                    xx = x - side * k * 2
                    path(f"M{xx-side*length:.1f} {yy-8:.1f} Q{xx-side*length*.4:.1f} {yy-1:.1f} {xx:.1f} {yy:.1f}",
                         "none", 'stroke="#77b69a" stroke-width="1.5" stroke-linecap="round" opacity=".8"')

        # Snow rests in soft, uneven ribbons on the upper branches.
        for side in (-1, 1):
            for t in (.38, .68, .94):
                x = center + side * half * t
                y = top + span * (t ** .82) - 4
                reach = half * .22
                inner = x - side * reach
                path(f"M{inner:.1f} {y-9:.1f} Q{x-side*reach*.4:.1f} {y-8:.1f} {x:.1f} {y:.1f} "
                     f"Q{x+side*3:.1f} {y+5:.1f} {x-side*reach*.22:.1f} {y+5:.1f} "
                     f"Q{x-side*reach*.5:.1f} {y+2:.1f} {inner:.1f} {y-9:.1f}Z",
                     "url(#snow)")

    # Curved light strings are sized for readability at desktop scale.
    for y, half in [(151, 34), (215, 57), (281, 81), (350, 108), (410, 132)]:
        path(f"M{250-half} {y-8} Q250 {y+24} {250+half} {y-8}",
             "none", 'stroke="#d6aa52" stroke-width="2.4" stroke-linecap="round"')
        for k in range(1, 6):
            t = k / 6
            x = 250 - half + 2 * half * t
            yy = (1-t)**2*(y-8) + 2*(1-t)*t*(y+24) + t*t*(y-8)
            circle(x, yy+2, 5, "#ffcf66", 'opacity=".25"')
            circle(x, yy+2, 2.7, "#fff3b7")

    ornaments = [(250, 130, 6), (225, 175, 8), (277, 190, 8),
                 (204, 244, 9), (250, 233, 8), (302, 251, 9),
                 (182, 308, 10), (228, 300, 9), (278, 316, 10), (327, 313, 9),
                 (155, 379, 11), (205, 365, 10), (253, 388, 11),
                 (300, 369, 10), (348, 386, 11)]
    for i, (x, y, r) in enumerate(ornaments):
        color = ("red", "blue", "gold")[i % 3]
        path(f"M{x} {y-r-5} v5", "none", 'stroke="#e8c878" stroke-width="1.5"')
        parts.append(f'<rect x="{x-3}" y="{y-r-2}" width="6" height="4" rx="1" fill="#d2a64e"/>')
        circle(x, y+1, r, f"url(#{color})", 'stroke="#65502d" stroke-width=".8"')
        circle(x-r*.32, y-r*.32, max(1.5, r*.23), "#ffffff", 'opacity=".8"')
        path(f"M{x-r*.5:.1f} {y+r*.4:.1f} Q{x:.1f} {y+r*.8:.1f} {x+r*.5:.1f} {y+r*.3:.1f}",
             "none", 'stroke="#ffffff" stroke-width="1" opacity=".45"')

    # Faceted five-point star.
    points = []
    for i in range(10):
        angle = -math.pi / 2 + i * math.pi / 5
        radius = 23 if i % 2 == 0 else 10
        points.append((250 + radius * math.cos(angle), 35 + radius * math.sin(angle)))
    coords = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    parts.append(f'<polygon points="{coords}" fill="url(#gold)" stroke="#b57a2f" stroke-width="1.5" stroke-linejoin="round"/>')
    for i in range(0, 10, 2):
        x1, y1 = points[i]
        x2, y2 = points[(i+1) % 10]
        path(f"M250 35 L{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}Z", "#fff1a0", 'opacity=".7"')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    destination = Path(__file__).resolve().parents[1] / "Tree-illustrated.svg"
    destination.write_text(make_tree(), encoding="utf-8")

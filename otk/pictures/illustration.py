"""A small illustration kit: softly lit shapes, for textbook-style science pictures.

Matplotlib patches are flat. Here every shape is a mask; blurring the mask gives
a height map, and lighting that from the upper left gives the rounded look of a
printed biology plate. Everything is drawn at twice the final size and scaled
down, so edges are smooth. Coordinates are final pixels, y downwards.

Only digits and Latin letters are drawn, in the font bundled with matplotlib,
so nothing depends on fonts installed on the server.
"""

from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path
from random import Random

import numpy as np
from matplotlib import font_manager
from PIL import Image, ImageColor, ImageDraw, ImageFont

from ._output import save_image

SCALE = 2
EDGE = 3  # masks are rasterised this much finer again, then averaged down
INK = "#26323f"
LEADER = "#3c4a59"
Point = tuple[float, float]


def rgb(colour: str) -> np.ndarray:
    return np.array(ImageColor.getrgb(colour), dtype=np.float32)


def mix(a: str, b: str, share: float) -> str:
    """``a`` moved ``share`` of the way to ``b``."""
    value = rgb(a) * (1 - share) + rgb(b) * share
    return "#" + "".join(f"{int(round(float(v))):02x}" for v in value)


@lru_cache(maxsize=32)
def _font(size: int, bold: bool, italic: bool) -> ImageFont.FreeTypeFont:
    path = font_manager.findfont(font_manager.FontProperties(
        family="DejaVu Sans", weight="bold" if bold else "normal",
        style="oblique" if italic else "normal"))
    return ImageFont.truetype(path, size)


def _blur(cover: np.ndarray, radius: float) -> np.ndarray:
    """Three box passes, near enough a Gaussian. In floats: PIL's 8-bit blur leaves bands."""
    width = max(int(round(radius)), 1) * 2 + 1
    out = cover
    for axis in (0, 1):
        for _ in range(3):
            pad = [(0, 0), (0, 0)]
            pad[axis] = (width // 2 + 1, width // 2)
            total = np.cumsum(np.pad(out, pad), axis=axis, dtype=np.float64)
            out = (np.take(total, range(width, total.shape[axis]), axis)
                   - np.take(total, range(total.shape[axis] - width), axis)) / width
    return out.astype(np.float32)


# ---- outlines ---------------------------------------------------------------

def smooth(points: list[Point], closed: bool = False, steps: int = 14) -> list[Point]:
    """A Catmull-Rom curve through ``points``."""
    n = len(points)
    out: list[Point] = []
    for i in range(n if closed else n - 1):
        if closed:
            p = [points[(i + k) % n] for k in (-1, 0, 1, 2)]
        else:
            p = [points[min(max(i + k, 0), n - 1)] for k in (-1, 0, 1, 2)]
        for s in range(steps):
            t = s / steps
            out.append(tuple(
                0.5 * (2 * p[1][a] + (p[2][a] - p[0][a]) * t
                       + (2 * p[0][a] - 5 * p[1][a] + 4 * p[2][a] - p[3][a]) * t * t
                       + (3 * p[1][a] - p[0][a] - 3 * p[2][a] + p[3][a]) * t ** 3)
                for a in (0, 1)))
    if not closed:
        out.append(points[-1])
    return out


def ellipse(cx: float, cy: float, rx: float, ry: float, angle: float = 0.0) -> list[Point]:
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    out = []
    for k in range(120):
        x, y = rx * math.cos(k * math.pi / 60), ry * math.sin(k * math.pi / 60)
        out.append((cx + x * c - y * s, cy + x * s + y * c))
    return out


def blob(cx: float, cy: float, rx: float, ry: float, wobble: float, seed: int,
         knots: int = 11) -> list[Point]:
    """An uneven rounded outline; the same seed always gives the same shape."""
    rng = Random(seed)
    ring = []
    for k in range(knots):
        a, r = 2 * math.pi * k / knots, 1 + rng.uniform(-wobble, wobble)
        ring.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    return smooth(ring, closed=True)


def rounded(x0: float, y0: float, x1: float, y1: float, r: float) -> list[Point]:
    out = []
    for cx, cy, start in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0),
                          (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(16):
            a = math.radians(start + 6 * k)
            out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


def place(points: list[Point], cx: float, cy: float, angle: float = 0.0,
          size: float = 1.0) -> list[Point]:
    """Local coordinates turned by ``angle`` degrees and moved to (cx, cy)."""
    c, s = math.cos(math.radians(angle)) * size, math.sin(math.radians(angle)) * size
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in points]


# ---- the canvas -------------------------------------------------------------

class Canvas:
    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.pixels = np.full((height * SCALE, width * SCALE, 3), 255, dtype=np.float32)

    def _mask(self, points, margin: float, stroke: float | None):
        """The shape's coverage in a crop around it, and where the crop sits."""
        pad = margin + (stroke or 0)
        xs, ys = [p[0] for p in points], [p[1] for p in points]
        x0 = max(int((min(xs) - pad) * SCALE), 0)
        y0 = max(int((min(ys) - pad) * SCALE), 0)
        x1 = min(int((max(xs) + pad) * SCALE) + 1, self.width * SCALE)
        y1 = min(int((max(ys) + pad) * SCALE) + 1, self.height * SCALE)
        image = Image.new("L", (max(x1 - x0, 1) * EDGE, max(y1 - y0, 1) * EDGE), 0)
        draw = ImageDraw.Draw(image)
        local = [((x * SCALE - x0) * EDGE, (y * SCALE - y0) * EDGE) for x, y in points]
        if stroke is None:
            draw.polygon(local, fill=255)
        else:
            # One quad per segment and a disc on every joint: no cracks on tight curves.
            w = stroke * SCALE * EDGE / 2
            for (ax, ay), (bx, by) in zip(local, local[1:]):
                length = math.hypot(bx - ax, by - ay)
                if length:
                    nx, ny = (ay - by) / length * w, (bx - ax) / length * w
                    draw.polygon([(ax + nx, ay + ny), (bx + nx, by + ny),
                                  (bx - nx, by - ny), (ax - nx, ay - ny)], fill=255)
            for x, y in local:
                draw.ellipse((x - w, y - w, x + w, y + w), fill=255)
        return image.reduce(EDGE), x0, y0

    def _blend(self, x0: int, y0: int, colour: np.ndarray, alpha: np.ndarray) -> None:
        h, w = alpha.shape
        view = self.pixels[y0:y0 + h, x0:x0 + w]
        view += (colour - view) * alpha[..., None]

    def shape(self, points, colour: str, *, depth: float = 10, light: float = 0.55,
              shade: float = 0.38, alpha: float = 1.0, shadow: float = 0.0,
              stroke: float | None = None) -> None:
        """A lit solid. ``depth`` is how far in from the edge the rounding reaches."""
        image, x0, y0 = self._mask(points, 2 + shadow * 3, stroke)
        cover = np.asarray(image, np.float32) / 255
        if shadow:
            soft = _blur(cover, shadow * SCALE)
            drop = int(shadow * 0.7 * SCALE)
            soft = np.pad(soft, ((drop, 0), (drop, 0)))[:soft.shape[0], :soft.shape[1]]
            self._blend(x0, y0, rgb("#2b3442"), soft * 0.24)
        base = np.broadcast_to(rgb(colour), (*cover.shape, 3))
        if depth and min(cover.shape) > 2:
            r = depth * SCALE / 2
            height = _blur(cover, r)
            gy, gx = np.gradient(height)
            slope = np.clip((gx * 0.55 + gy * 0.83) * r * 2.2, -1, 1)
            up = (np.clip(slope, 0, 1) * light)[..., None]
            down = (np.clip(-slope, 0, 1) * shade)[..., None]
            base = base + (255 - base) * up
            base = base * (1 - down)
        self._blend(x0, y0, base, cover * alpha)

    def tube(self, points, width: float, colour: str, **kw) -> None:
        kw.setdefault("depth", width * 0.6)
        self.shape(points, colour, stroke=width, **kw)

    def line(self, points, width: float, colour: str, alpha: float = 1.0) -> None:
        self.shape(points, colour, stroke=width, depth=0, alpha=alpha)

    def outline(self, points, width: float, colour: str, alpha: float = 1.0) -> None:
        self.line([*points, points[0], points[1]], width, colour, alpha)

    def solid(self, points, colour: str, *, edge: str | None = None, width: float = 2.2,
              **kw) -> None:
        """A lit shape with a thin darker outline of its own colour."""
        self.shape(points, colour, **kw)
        self.outline(points, width, edge or mix(colour, "#1c2430", 0.45), 0.9)

    def text(self, x: float, y: float, words: str, size: float, colour: str = INK,
             bold: bool = True, italic: bool = False) -> None:
        font = _font(int(size * SCALE), bold, italic)
        left, top, right, bottom = font.getbbox(words, anchor="mm")
        x0 = int(x * SCALE + left) - 2
        y0 = int(y * SCALE + top) - 2
        image = Image.new("L", (int(right - left) + 6, int(bottom - top) + 6), 0)
        ImageDraw.Draw(image).text((x * SCALE - x0, y * SCALE - y0), words, fill=255,
                                   font=font, anchor="mm")
        self._blend(x0, y0, rgb(colour), np.asarray(image, np.float32) / 255)

    def arrow(self, points, width: float, colour: str, head: float | None = None) -> None:
        head = head or width * 4.2
        (x0, y0), (x1, y1) = points[-2], points[-1]
        angle = math.degrees(math.atan2(y1 - y0, x1 - x0))
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        self.line([*points[:-1], (x1 - c * head * 0.7, y1 - s * head * 0.7)], width, colour)
        self.shape(place([(0, 0), (-head, -head * 0.46), (-head * 0.78, 0),
                          (-head, head * 0.46)], x1, y1, angle), colour, depth=0)

    def badge(self, x: float, y: float, words: str, radius: float = 27) -> None:
        ring = ellipse(x, y, radius, radius)
        self.shape(ring, "#ffffff", depth=0, shadow=4)
        self.outline(ring, 2.6, LEADER)
        self.text(x, y, words, radius * 1.12)

    def label(self, tip: Point, at: Point, words: str) -> None:
        """A leader from a part to its badge, cased in white so it reads on any colour."""
        self.line([tip, at], 6.5, "#ffffff", 0.85)
        self.line([tip, at], 2.6, LEADER)
        self.shape(ellipse(*tip, 7.5, 7.5), "#ffffff", depth=0)
        self.shape(ellipse(*tip, 5, 5), LEADER, depth=0)
        self.badge(*at, words)

    def crop(self, height: int, top: int = 0) -> None:
        """Keep rows ``top`` to ``height``, so shapes run off the plate with no lit edge there.

        What is drawn next is placed from the new top edge.
        """
        self.height = height - top
        self.pixels = self.pixels[top * SCALE:height * SCALE]

    def restore(self, before: np.ndarray, *regions: list[Point]) -> None:
        """Put back the pixels of ``before`` where all ``regions`` overlap.

        A tube drawn in one piece can so pass in front of a shape and then behind it.
        """
        cover = np.ones(self.pixels.shape[:2], dtype=np.float32)
        for region in regions:
            image, x0, y0 = self._mask(region, 0, None)
            part = np.zeros_like(cover)
            part[y0:y0 + image.height, x0:x0 + image.width] = np.asarray(image, np.float32) / 255
            cover *= part
        self.pixels += (before - self.pixels) * cover[..., None]

    def save(self, asset_id: str) -> Path:
        image = Image.fromarray(np.clip(self.pixels + 0.5, 0, 255).astype(np.uint8))
        image = image.resize((self.width, self.height), Image.LANCZOS)
        return save_image(image, asset_id)

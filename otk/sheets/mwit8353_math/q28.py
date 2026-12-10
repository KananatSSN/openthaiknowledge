"""ข้อ 28 — purple rgb(255, 0, 255) is hsl(300°, 100%, 50%) by the page's formulas: h − 3s + l = 300 − 300 + 50 = 50.

The answer is h − 3s + l. ``solve`` uses the page's formulas; ``check`` takes the hue as the angle of the chroma vector (atan2) and the saturation in its (max − min)/(max + min) form; the
variants stay on primary and secondary colours, where the two hues agree.
"""

import math

PARAMS = {"rgb": (255, 0, 255)}
ANSWER = 50.0
VARIANTS = [{"rgb": (255, 0, 0)}, {"rgb": (0, 255, 255)}, {"rgb": (128, 128, 0)}]
TOL = 1e-6


def solve(rgb=(255, 0, 255)):
    c1, c2, c3 = (v / 255 for v in rgb)
    mx, mn = max(c1, c2, c3), min(c1, c2, c3)
    lum = (mx + mn) / 2
    sat = 0 if mx == mn else (mx - mn) / (1 - abs(2 * lum - 1))
    if mx == mn:
        hp = 0
    elif mx == c1:
        hp = ((c2 - c3) / (mx - mn)) % 6
    elif mx == c2:
        hp = (c3 - c1) / (mx - mn) + 2
    else:
        hp = (c1 - c2) / (mx - mn) + 4
    return 60 * hp - 3 * 100 * sat + 100 * lum


def check(rgb=(255, 0, 255)):
    r, g, b = (v / 255 for v in rgb)
    mx, mn = max(r, g, b), min(r, g, b)
    lum = (mx + mn) / 2
    if mx == mn:
        sat = 0.0
    elif lum <= 0.5:
        sat = (mx - mn) / (mx + mn)
    else:
        sat = (mx - mn) / (2 - mx - mn)
    hue = math.degrees(math.atan2(math.sqrt(3) / 2 * (g - b), r - (g + b) / 2)) % 360 if mx != mn else 0.0
    return hue - 3 * 100 * sat + 100 * lum

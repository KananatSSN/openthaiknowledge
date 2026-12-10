"""ข้อ 1.27 — water in the pyramid grows as the cube of its depth (2 mL at 2 cm, so z³/4); a 4 cm pyramid holds 16 mL and the prism takes
3 × 4²/4 = 12 mL a centimetre: 16 + 4 × 12 = 64 = 2 + 62 at 8 cm. Three more centimetres take 36 mL.

The answer is the water to add. ``check`` searches the pyramid's height."""

from fractions import Fraction

PARAMS = {'v1': 2, 'h1': 2, 'v2': 62, 'h2': 6, 'more': 3}
ANSWER = 36
VARIANTS = [{'more': 5}, {'v2': 46, 'h2': 4}, {'v1': 16, 'h1': 4, 'v2': 48, 'h2': 4}]
NOTE = "The prism's cross-section is the pyramid's top, so it holds 3k·H² per centimetre."


def solve(v1=2, h1=2, v2=62, h2=6, more=3):
    k = Fraction(v1, h1 ** 3)                       # volume = k z³ inside the pyramid
    total, top = v1 + v2, h1 + h2
    for H in range(1, 100):
        if k * H ** 3 + (top - H) * 3 * k * H * H == total and H <= top:
            v = more * 3 * k * H * H
            return int(v) if v.denominator == 1 else float(v)
    return None


def check(v1=2, h1=2, v2=62, h2=6, more=3):
    k = v1 / h1 ** 3
    for i in range(1, 4000):
        H = i / 100
        if H > h1 + h2:
            break
        vol = lambda z: k * z ** 3 if z <= H else k * H ** 3 + (z - H) * 3 * k * H * H
        if abs(vol(h1 + h2) - (v1 + v2)) < 1e-6:
            v = vol(h1 + h2 + more) - vol(h1 + h2)
            return int(round(v)) if abs(v - round(v)) < 1e-6 else v
    return None

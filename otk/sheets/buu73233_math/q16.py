"""ข้อ 16 — the region of ∫₁⁴∫₂^{y+1} f dx dy: between x = 2 and x = y + 1 for 1 ≤ y ≤ 4, the triangle (2, 1), (2, 4), (5, 4).

A sketch; the answer records the vertices (``_tri``). ``check`` scans the region's indicator on a fine grid and reads its extreme
points.
"""

from ._tri import corners

PARAMS = {"b": 4.0, "k": 1.0}
ANSWER = ((2.0, 1.0), (2.0, 4.0), (5.0, 4.0))
VARIANTS = [{"b": 6.0}, {"k": 0.0}, {"b": 3.0, "k": -1.0}]
TOL = 1e-6
NOTE = "A sketch; recorded as the triangle's vertices."


def solve(b=4.0, k=1.0):
    return corners(2.0 - k, b, 2.0, k)


def check(b=4.0, k=1.0):
    pts = []
    for i in range(0, 1201):
        y = (2.0 - k) + (b - (2.0 - k)) * i / 1200
        right = y + k
        if right >= 2.0:
            pts += [(2.0, y), (right, y)]
    bottom = min(p[1] for p in pts)
    top = max(p[1] for p in pts)
    far = max(p[0] for p in pts if abs(p[1] - top) < 1e-12)
    return ((2.0, bottom), (2.0, top), (far, top))

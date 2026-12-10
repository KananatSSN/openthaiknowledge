"""ข้อ 19 — the ball touches all five faces, so the height is 2r = 4 and the triangle's inradius is 2: side 4√3, area 12√3, volume
48√3 = 0 + 48√3: a + b + c = 51.

The answer is a + b + c. ``solve`` uses V = 6√3 r³; ``check`` bisects the side for the inradius and divides the volume by √3."""

PARAMS = {'r': 2}
ANSWER = 51
VARIANTS = [{'r': 1}, {'r': 3}, {'r': 4}]


def solve(r=2):
    return 0 + 6 * r ** 3 + 3


def check(r=2):
    import math
    lo, hi = 0.0, 100.0 * r
    for _ in range(200):
        s = (lo + hi) / 2
        inr = (math.sqrt(3) / 4 * s * s) / (3 * s / 2)
        lo, hi = (s, hi) if inr < r else (lo, s)
    vol = math.sqrt(3) / 4 * lo * lo * 2 * r
    b = round(vol / math.sqrt(3))
    assert abs(b * math.sqrt(3) - vol) < 1e-6
    return 0 + b + 3

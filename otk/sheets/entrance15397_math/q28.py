"""ข้อ 28 — |(u + v) × (u − v)|/2 = |u × v| = √3 − 1/√3 = 2/√3, not 2.

``check`` measures each claim."""
from math import hypot, sqrt

PARAMS = {'area': 2}
ANSWER = '3'
VARIANTS = [{'area': 2 / sqrt(3)}]


def solve(area=2):
    return 'ไม่มี' if abs(area - 2 / sqrt(3)) < 1e-9 else '3'


def check(area=2):
    n = (2 / sqrt(5), 1 / sqrt(5))
    one = abs(hypot(*n) - 1) < 1e-9 and abs(n[0] * 1 + n[1] * -2) < 1e-9           # (1, −2) lies along the line
    two = all(any(u * v + x * y == p * v + q * y for p in range(-3, 4) for q in range(-3, 4))
              for u in range(-2, 3) for x in range(-2, 3) for v, y in ((1, 0), (2, -1), (0, 3)))
    s, d = (2, 1 / sqrt(3) + sqrt(3)), (0, 1 / sqrt(3) - sqrt(3))
    a, b, c = hypot(*s), hypot(*d), hypot(s[0] - d[0], s[1] - d[1])
    h = (a + b + c) / 2
    three = abs(sqrt(h * (h - a) * (h - b) * (h - c)) - area) < 1e-9
    D = (9 + 8 - -2, 3 + 6 - 1)
    four = (D[0] + 2) * 1 - (D[1] - 1) * 3 == 0
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'

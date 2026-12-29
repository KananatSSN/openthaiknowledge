"""ข้อ 17 — sin C = √3/2, so C is 60° or 120°; C = 120° gives the area 3 − √3, the one listed.

``check`` finds BC from the cosine rule and uses Heron's formula."""
from math import sqrt

PARAMS = {'k': 1}                               # sides √(12k) and √(8k)
ANSWER = '3'
VARIANTS = [{'k': 2}]


def _pick(areas):
    o = (2 * sqrt(3) * (sqrt(3) - 1), 2 * (sqrt(3) + 1), sqrt(3) * (sqrt(3) - 1), sqrt(3) + 1)
    return ', '.join(str(i) for i, v in enumerate(o, 1) if any(abs(v - s) < 1e-9 for s in areas))


def solve(k=1):
    return _pick([k * (3 - sqrt(3)), k * (3 + sqrt(3))])


def check(k=1):
    c, b = sqrt(12 * k), sqrt(8 * k)
    # b² = c² + a² − 2ca cos 45°
    h = c / sqrt(2)
    out = []
    for a in (h - sqrt(h * h - c * c + b * b), h + sqrt(h * h - c * c + b * b)):
        s = (a + b + c) / 2
        out.append(sqrt(s * (s - a) * (s - b) * (s - c)))
    return _pick(out)

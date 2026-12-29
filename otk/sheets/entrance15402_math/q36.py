"""ข้อ 36 — Half the long side r cos θ and height r sin θ: the area r² sin 2θ is greatest at 45°, so √2r − r/√2 = (√2/2)r.

``check`` searches over the height, with r = 1."""
from math import sqrt

PARAMS = {'part': 'half'}                       # half a circle, or a quarter
ANSWER = sqrt(2) / 2
VARIANTS = [{'part': 'quarter'}]


def solve(part='half'):
    return sqrt(2) - 1 / sqrt(2) if part == 'half' else 0


def check(part='half'):
    k = 2 if part == 'half' else 1
    lo, hi = 0.0, 1.0
    for _ in range(200):                        # the area rises, then falls
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if a * a * (1 - a * a) < b * b * (1 - b * b) else (lo, b)
    return round(k * sqrt(1 - lo * lo) - lo, 6) if part != 'half' else k * sqrt(1 - lo * lo) - lo


TOL = 1e-6

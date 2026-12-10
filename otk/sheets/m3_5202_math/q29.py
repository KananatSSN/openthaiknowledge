"""ข้อ 29 — edge 13 and base 10 give slant height 12, so the five faces total 5·(10·12/2) = 300 (option 2).

The answer is the lateral area for n sides, side s and lateral edge e. ``check`` uses Heron's formula per face."""

PARAMS = {'n': 5, 's': 10, 'e': 13}
ANSWER = 300
VARIANTS = [{'n': 4}, {'s': 24, 'e': 13}, {'n': 6, 's': 16, 'e': 17}]
TOL = 1e-9


def solve(n=5, s=10, e=13):
    import math
    v = n * s * math.sqrt(e * e - (s / 2) ** 2) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(n=5, s=10, e=13):
    import math
    p = (s + 2 * e) / 2
    v = n * math.sqrt(p * (p - s) * (p - e) ** 2)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v

"""ข้อ 6 — the area grows like x^(3/2), so a^(3/2) = 8^(3/2)/2 and a³ = 512/4.

``check`` halves for a with the area added in strips."""
from math import sqrt

PARAMS = {'end': 8}
ANSWER = 128
TOL = 1e-5
VARIANTS = [{'end': 4}, {'end': 2}]


def solve(end=8):
    return end ** 3 / 4


def check(end=8):
    def area(x, n=400):                         # x = t², so the strips are smooth
        h = sqrt(x) / n
        return sum(sqrt(2) * 2 * ((i + 0.5) * h) ** 2 * h for i in range(n))
    lo, hi, half = 0.0, float(end), area(end) / 2
    for _ in range(60):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if area(a) < half else (lo, a)
    return lo ** 3

"""ข้อ 8 — the sum is (a − b)⁸; squaring gives x² + x − 1 = 0, both roots pass, and (a − b)² = 5, so 5⁴ = 625.

``check`` finds the roots of the printed equation and adds the nine terms."""
from math import comb, sqrt

PARAMS = {'c': 5, 'n': 8}
ANSWER = 625
VARIANTS = [{'c': 4.75}, {'n': 6}]


def solve(c=5, n=8):
    # 3x + c = x² + 4x + 4, that is x² + x + 4 − c = 0
    return (1 - 4 * (4 - c)) ** (n // 2)


def check(c=5, n=8):
    def f(x):
        return sqrt(3 * x + c) - x - 2
    peak = (9 / 4 - c) / 3              # f rises up to here and falls after it
    ends = []
    for out in (-c / 3, 20.0):
        inn = peak
        for _ in range(100):
            mid = (out + inn) / 2
            out, inn = (mid, inn) if f(mid) < 0 else (out, mid)
        ends.append(inn)
    a, b = ends
    return sum((-1) ** k * comb(n, k) * a ** (n - k) * b ** k for k in range(n + 1))

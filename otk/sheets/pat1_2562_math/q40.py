"""ข้อ 40 — 2(b + 3) = a + c + 4 and a + c = 14 − b give b = 4, a + c = 10, ac = 16; a² + b² + c² = 100 − 32 + 16 = 84.

The sum is ``s`` and the terms added are 3 = ``p`` and 4 = ``q``. ``check`` bisects for the ratio r ≥ 1."""
from fractions import Fraction

PARAMS = {'s': 14, 'p': 3, 'q': 4}
ANSWER = 84
VARIANTS = [{'s': 20}, {'p': 4}, {'s': 30, 'p': 5, 'q': 1}]


def solve(s, p, q):
    b = Fraction(s - 2 * p + q, 3)
    return (s - b) ** 2 - 2 * b * b + b * b


def check(s, p, q):
    def terms(r):
        a = s / (1 + r + r * r)
        return a, a * r, a * r * r
    gap = lambda r: terms(r)[0] + terms(r)[2] + q - 2 * (terms(r)[1] + p)
    lo, hi = 1.0, 1e6
    assert gap(lo) < 0 < gap(hi)
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if gap(r) < 0 else (lo, r)
    return sum(t * t for t in terms(lo))

"""ข้อ 4 — with the middle root g, the pairs add to g·(sum of roots): 7g = −42, g = −6, and a = −g³ = 216 (roots 4, −6, 9).

``p`` and ``q`` are the −7 and −42. ``check`` finds the common ratio by bisection."""
from fractions import Fraction

PARAMS = {'p': -7, 'q': -42}
ANSWER = 216
VARIANTS = [{'p': -14, 'q': 56}, {'p': -13, 'q': 39}, {'q': 14}]


def solve(p, q):
    return -Fraction(q, -p) ** 3


def check(p, q):
    middle = lambda r: -p / (1 + r + 1 / r)
    gap = lambda r: middle(r) ** 2 * (1 + r + 1 / r) - q
    R = [s * (0.00137 + k / 1000) for s in (-1, 1) for k in range(998)]
    out = set()
    for a, b in zip(R, R[1:]):
        if a * b > 0 and gap(a) * gap(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if gap(m) * gap(a) > 0 else (a, m)
            out.add(round(-middle(a) ** 3, 6))
    return out.pop() if len(out) == 1 else None

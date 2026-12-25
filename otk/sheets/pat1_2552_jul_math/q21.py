"""ข้อ 21 — 3 is one eigenvalue and 4/3 the other, so det(A + 3I) = 6·13/3 = 26.

``d`` and ``k`` are the 4 and 3. ``check`` goes through matrices of whole numbers."""
from fractions import Fraction

PARAMS = {'d': 4, 'k': 3}
ANSWER = 26
VARIANTS = [{'d': 2, 'k': 1}, {'d': 6, 'k': 2}, {'d': -3, 'k': 1}]


def solve(d, k):
    return 2 * k * (k + Fraction(d, k))


def check(d, k):
    # halves and thirds may be needed, so the entries are p/3
    out = set()
    R = range(-9, 28)
    for p in R:
        for s in R:
            if (p - 3 * k) * (s - 3 * k) == p * s - 9 * d:    # bc is the same in both determinants
                out.add(Fraction((p + 3 * k) * (s + 3 * k) - (p * s - 9 * d), 9))
    return out.pop() if len(out) == 1 else None

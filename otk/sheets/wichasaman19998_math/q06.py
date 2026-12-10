"""ข้อ 6 — a₁₁/a₈ = r³ = 3/81 = 1/27, so r = 1/3.

The answer is the real common ratio. ``solve`` takes the exact cube root; ``check`` bisects on rᵏ."""

from fractions import Fraction

PARAMS = {'ai': 81, 'aj': 3, 'i': 8, 'j': 11}
ANSWER = Fraction(1, 3)
VARIANTS = [{'aj': -3}, {'ai': 2, 'aj': 32, 'j': 12}, {'ai': 5, 'aj': 40, 'i': 2, 'j': 5}]


def solve(ai=81, aj=3, i=8, j=11):
    q, k = Fraction(aj, ai), j - i
    root = lambda n: next(s * r for r in range(abs(n) + 1) for s in (1, -1) if (s * r) ** k == n)
    return Fraction(root(q.numerator), root(q.denominator))


def check(ai=81, aj=3, i=8, j=11):
    k, target = j - i, aj / ai
    lo, hi = -10.0, 10.0                              # odd k: rᵏ increases; even k: take r > 0
    if k % 2 == 0:
        lo = 0.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** k < target else (lo, mid)
    return lo

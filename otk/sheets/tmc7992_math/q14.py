"""ข้อ 14 — With a₁ = a the terms are a, 2 − a, 1 + a, 4 − a, 3 + a, 8 − a, 5 + a, 12 − a: a₈ is the largest for 0 < a < 1.

No sequence of positive whole numbers fits (a₁ + a₂ = 2 with a₁ < a₂), so the check uses positive fractions a < 1. ``check``
builds the sequences; n is the number of terms."""
from fractions import Fraction

PARAMS = {'n': 8}
ANSWER = 'a8'
VARIANTS = [{'n': 7}]


def solve(n=8):
    # n = 7: 8 − a against 5 + a
    return {8: 'a8', 7: 'a6'}[n]


def check(n=8):
    top = set()
    for k in range(1, 20):
        a = [Fraction(k, 20)]
        for p in (2, 3, 5, 7, 11, 13, 17)[:n - 1]:
            a.append(p - a[-1])
        assert min(a) > 0 and a[0] < a[1]
        top.add(f'a{a.index(max(a)) + 1}')
    assert len(top) == 1
    return top.pop()

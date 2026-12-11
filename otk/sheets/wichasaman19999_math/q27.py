"""ข้อ 27 — with r = −5/4 the even powers are positive (26 terms: 1, (5/4)², …) and the odd ones negative (25 terms).
Sorted, the 25 negatives come first, so the median (26th) is the smallest positive term, 1.

The answer is the median of the n terms. ``check`` sorts the exact terms."""

from fractions import Fraction

PARAMS = {'a1': 1, 'r': Fraction(-5, 4), 'n': 51}
ANSWER = 1
VARIANTS = [{'n': 49}, {'r': Fraction(-2, 3), 'n': 7}, {'a1': 3, 'r': Fraction(-3, 2), 'n': 11}]


def solve(a1=1, r=Fraction(-5, 4), n=51):
    assert r < 0 and a1 > 0 and n % 2
    pos = [a1 * r ** k for k in range(0, n, 2)]      # (n + 1)/2 positives
    neg = (n - 1) // 2
    # the median is the ((n + 1)/2)-th value: one past the negatives, the smallest positive
    assert neg + 1 == (n + 1) // 2
    return min(pos)


def check(a1=1, r=Fraction(-5, 4), n=51):
    terms = sorted(a1 * r ** k for k in range(n))
    return terms[n // 2]

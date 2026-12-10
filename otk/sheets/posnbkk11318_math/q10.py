"""ข้อ 10 — (n, n + 1, n + 2) is a triangle for n > 1 and obtuse when n² + (n + 1)² < (n + 2)², i.e. n < 3: only (2, 3, 4), so the
probability is 1/C(9, 3) = 1/84 and a + b = 85.

The answer is a + b for {1, …, N}. ``check`` tests every triple by the law of cosines."""

from fractions import Fraction

PARAMS = {'N': 9}
ANSWER = 85
VARIANTS = [{'N': 6}, {'N': 12}, {'N': 20}]


def solve(N=9):
    from math import comb
    good = sum(1 for n in range(2, N - 1) if n * n + (n + 1) ** 2 < (n + 2) ** 2)
    v = Fraction(good, comb(N, 3))
    return v.numerator + v.denominator


def check(N=9):
    from itertools import combinations
    good = tot = 0
    for t in combinations(range(1, N + 1), 3):
        tot += 1
        a, b, c = t
        if b == a + 1 and c == b + 1 and a + b > c:
            cosC = (a * a + b * b - c * c) / (2 * a * b)
            good += cosC < 0
    v = Fraction(good, tot)
    return v.numerator + v.denominator

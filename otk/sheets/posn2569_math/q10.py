"""ข้อ 10 — a, a + 1, a + 2 form an obtuse triangle only for a = 2 (2, 3, 4), so the probability is 1/C(9, 3) = 1/84 and a + b = 85.

Generalised to gap d among 1..N. The answer is numerator + denominator. ``check`` tries every triple."""

PARAMS = {'N': 9, 'd': 1}
ANSWER = 85
VARIANTS = [{'N': 12}, {'N': 12, 'd': 2}, {'N': 20, 'd': 2}]


def solve(N=9, d=1):
    from math import comb, gcd
    fav = max(0, min(3 * d - 1, N - 2 * d) - d)
    tot = comb(N, 3)
    g = gcd(fav, tot)
    return fav // g + tot // g


def check(N=9, d=1):
    from itertools import combinations
    from fractions import Fraction as Fr
    fav = tot = 0
    for x, y, z in combinations(range(1, N + 1), 3):
        tot += 1
        if y - x == d and z - y == d and x + y > z and x * x + y * y < z * z:
            fav += 1
    p = Fr(fav, tot)
    return p.numerator + p.denominator

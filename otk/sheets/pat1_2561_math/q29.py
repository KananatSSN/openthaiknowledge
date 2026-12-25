"""ข้อ 29 — with am = bn = c and 1 < a < b ≤ c: a/m = a²/c < b = c/n (ก true); bm > am = c (ข false);
n(1 + m) < c(1 + m) because n = c/b < c (ค true).

ค is taken as n + mn < k(c + mc); it holds for every case exactly when k > 1/3, since b ≥ 3. ``check`` tests every
(a, b, c) with c ≤ 60."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 'กค'
VARIANTS = [{'k': Fraction(1, 2)}, {'k': Fraction(1, 3)}, {'k': Fraction(1, 5)}]


def solve(k):
    return 'กค' if k > Fraction(1, 3) else 'ก'


def check(k):
    truth = [True, True, True]
    for c in range(2, 61):
        divs = [d for d in range(2, c + 1) if c % d == 0]
        for a in divs:
            for b in divs:
                if a < b:
                    m, n = c // a, c // b
                    truth[0] &= a * n < c * m
                    truth[1] &= b * m < c
                    truth[2] &= n + m * n < k * (c + m * c)
    return ''.join(s for s, t in zip('กขค', truth) if t)

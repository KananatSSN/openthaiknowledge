"""ข้อ 5 — (y − 2·2ˣ)(y + 2ˣ) = 0 with y > 0 gives y = 2^(x + 1); then 3x² + 5x − 22 = 0: x = 2 or −11/3.

``check`` scans x with the y of the second equation; c is the constant of the first."""
from fractions import Fraction
from math import isqrt, log, sqrt

PARAMS = {'c': 9}
ANSWER = '(2, 8) และ (−11/3, 2^(−8/3))'
VARIANTS = [{'c': 1}]


def pair(x):
    e = x + 1
    y = str(2 ** int(e)) if e.denominator == 1 and e >= 0 else f'2^({e})'
    return f'({x}, {y})'.replace('-', '−')


def solve(c=9):
    # x² = c − 5(x + 1)/3
    root = isqrt(25 + 12 * (3 * c - 5))
    return ' และ '.join(pair(Fraction(-5 + s * root, 6)) for s in (1, -1))


def check(c=9):
    def gap(x):
        t = 2 ** x
        y = (t + sqrt(t * t + 8 * t * t)) / 2
        return x * x - c + 5 * log(y) / log(8)
    found = []
    for k in range(-2000, 2000):
        lo, hi = k / 100 + 0.003, k / 100 + 0.013
        if gap(lo) * gap(hi) < 0:
            up = gap(hi) > 0
            for _ in range(60):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if (gap(x) < 0) == up else (lo, x)
            found.append(Fraction(lo).limit_denominator(1000))
    return ' และ '.join(pair(x) for x in sorted(found, reverse=True))

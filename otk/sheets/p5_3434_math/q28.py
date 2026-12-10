"""ข้อ 28 — dropped from 100 m and bouncing to half the fall each time, the ball travels 100 + 2(50 + 25 + 12.5 + 6.25) = 287.5 m up to its 5th landing (option 3).

The answer is the distance until the n-th landing. ``check`` follows the ball fall by fall."""

from fractions import Fraction

PARAMS = {'h': 100, 'n': 5}
ANSWER = 287.5
VARIANTS = [{'n': 4}, {'h': 64}, {'h': 80, 'n': 6}]


def solve(h=100, n=5):
    v = h + 2 * sum(Fraction(h, 2 ** k) for k in range(1, n))
    return int(v) if v.denominator == 1 else float(v)


def check(h=100, n=5):
    d, fall, hits = Fraction(0), Fraction(h), 0
    while True:
        d += fall
        hits += 1
        if hits == n:
            break
        fall /= 2
        d += fall
    v = d
    return int(v) if v.denominator == 1 else float(v)

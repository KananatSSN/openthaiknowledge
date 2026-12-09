"""ข้อ 2.3 — x rounding to 0.234 means 0.2335 ≤ x < 0.2345. Only (D) and (E) hold for all such x: 2x can round to 0.467 or 0.469,
the third decimal digit can be 3, and x can round to 0.2335 at four places. 16 + 32 = 48.

The answer is the sum of the true statements' weights. ``r`` is the rounded value in thousandths. ``solve`` works with the interval's
ends; ``check`` tests every x on a grid of millionths."""

from fractions import Fraction

PARAMS = {'r': 234, 'w': (2, 4, 8, 16, 32)}
ANSWER = 48
VARIANTS = [{'r': 312}, {'w': (1, 2, 4, 8, 16)}, {'r': 501}]


def solve(r=234, w=(2, 4, 8, 16, 32)):
    lo, hi = Fraction(2 * r - 1, 2000), Fraction(2 * r + 1, 2000)
    sts = [Fraction(2 * (2 * r) - 1, 2000) <= 2 * lo and 2 * hi <= Fraction(2 * (2 * r) + 1, 2000),
           False,                                     # lo itself has third digit r − 1
           hi - lo <= Fraction(1, 10000),
           True, True]
    return sum(wt for wt, s in zip(w, sts) if s)


def check(r=234, w=(2, 4, 8, 16, 32)):
    rnd = lambda x, p: int(x * 10 ** p * 2 + 1) // 2      # round half up, x ≥ 0
    xs = [Fraction(k, 10 ** 6) for k in range(r * 1000 - 1000, r * 1000 + 1000) if rnd(Fraction(k, 10 ** 6), 3) == r]
    lo = Fraction(2 * r - 1, 2000)
    sts = [all(rnd(2 * x, 3) == 2 * r for x in xs), all(int(x * 1000) % 10 == r % 10 for x in xs),
           all(rnd(x, 4) == 10 * r for x in xs), all(lo <= x < lo + Fraction(1, 1000) for x in xs),
           all(rnd(x, 3) == r for x in xs)]
    return sum(wt for wt, s in zip(w, sts) if s)

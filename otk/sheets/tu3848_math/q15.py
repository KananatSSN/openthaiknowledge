"""ข้อ 15 — (n − 1)² + (n + 1)² − 2 = 2n², so each of the 444 terms is ½: 222.

The answer is the sum. ``check`` adds exact fractions."""

from fractions import Fraction

PARAMS = {'lo': 101, 'hi': 544}
ANSWER = 222
VARIANTS = [{'hi': 200}, {'lo': 2}, {'lo': 10, 'hi': 30}]


def solve(lo=101, hi=544):
    v = Fraction(hi - lo + 1, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(lo=101, hi=544):
    v = sum(Fraction(n * n, (n - 1) ** 2 + (n + 1) ** 2 - 2) for n in range(lo, hi + 1))
    return int(v) if v.denominator == 1 else float(v)

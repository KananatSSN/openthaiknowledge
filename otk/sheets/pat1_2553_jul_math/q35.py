"""ข้อ 35 — a₈ + a₉ = a₁₀₈: (8β − 7)/10 + (9β − 7)/11 = (108β − 7)/110 gives 70β = 140, β = 2, the limit.

7 is ``c``. ``check`` uses the partial sums at two values of β."""
from fractions import Fraction

PARAMS = {'c': 7}
ANSWER = 2
VARIANTS = [{'c': 14}, {'c': 1}, {'c': -21}]


def solve(c):
    return Fraction(20 * c, 70)


def check(c):
    def gap(b):
        a = lambda n: Fraction(b * n - c, n + 2)
        return sum(map(a, range(1, 10))) - sum(map(a, range(1, 8))) - a(108)
    return Fraction(gap(0)) / (gap(0) - gap(1))           # linear in β

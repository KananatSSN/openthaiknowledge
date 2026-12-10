"""ข้อ 25 — with yᵢ = xᵢ/2 + 4: the mean is 8/2 + 4 = 8 (ก), the median transforms the same way (ข), the
standard deviation halves (ค), but a standard score is unchanged, not halved (ง false): 3 true.

The answer is how many of ก–ง hold for yᵢ = a·xᵢ + b when x̄ = mx; the statements keep their printed
8 and 1/2. ``check`` builds a concrete data set and computes every statistic."""

from fractions import Fraction
import statistics

PARAMS = {'a': Fraction(1, 2), 'b': 4, 'mx': 8}
ANSWER = 3
VARIANTS = [{'b': 3}, {'a': Fraction(-1, 2), 'b': 12}, {'a': 2, 'b': -8}]


def solve(a=Fraction(1, 2), b=4, mx=8):
    return sum((a * mx + b == 8, True, abs(a) == Fraction(1, 2), False))


def check(a=Fraction(1, 2), b=4, mx=8):
    xs = [Fraction(v) for v in (1, 2, 4, 5, 7, 9, 11, 12, 14, 15)]
    xs = [x + mx - sum(xs) / 10 for x in xs]                  # mean mx
    ys = [a * x + b for x in xs]
    sx, sy = statistics.pstdev([float(x) for x in xs]), statistics.pstdev([float(y) for y in ys])
    zx = [(float(x) - float(mx)) / sx for x in xs]
    zy = [(float(y) - float(sum(ys) / 10)) / sy for y in ys]
    return sum((sum(ys) / 10 == 8,
                statistics.median(ys) == a * statistics.median(xs) + b,
                abs(sy - sx / 2) < 1e-12,
                all(abs(u - v / 2) < 1e-12 for u, v in zip(zy, zx))))

"""ข้อ 34 — P₂₅ is at place 25·11/100 = 2.75: 12 + 0.75(x₃ − 12) = 13.5 gives x₃ = 14, so the mean is 179/10.

The place of Pₖ is k(n + 1)/100. ``check`` tries values of x₃ in the percentile rule."""
from fractions import Fraction

PARAMS = {'x2': 12, 'p25': 13.5, 'rest': 165}
ANSWER = 17.9
VARIANTS = [{'p25': 15}, {'rest': 155}]


def solve(x2=12, p25=13.5, rest=165):
    return (x2 + (p25 - x2) / 0.75 + rest) / 10


def check(x2=12, p25=13.5, rest=165):
    def percentile(row, k):
        at = Fraction(k * (len(row) + 1), 100)
        i = int(at)
        return row[i - 1] + (at - i) * (row[i] - row[i - 1])
    (x3,) = [x for x in (Fraction(i, 4) for i in range(4 * x2, 120))
             if percentile([8, x2, x] + [30] * 7, 25) == Fraction(p25)]
    return float((x3 + rest) / 10)

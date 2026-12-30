"""ข้อ 26 — x = 25/128 and x = 1 − 25/128, with sum 1.

``check`` searches the 128ths; v is the numerator 25."""
from fractions import Fraction

PARAMS = {'v': 25}
ANSWER = 1
VARIANTS = [{'v': 64}]


def solve(v=25):
    # v = 64 is the top of the graph, reached once
    return 1 if v < 64 else 0.5


def check(v=25):
    def f(x):
        return 2 * x if 2 * x <= 1 else 2 * (1 - x)
    return float(sum(Fraction(k, 128) for k in range(1, 128) if f(Fraction(k, 128)) == Fraction(v, 64)))

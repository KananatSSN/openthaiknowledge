"""ข้อ 12 — f′ = 6x(x − 1) is negative on (0, 1) and positive on (1, 3).

``check`` compares values in small steps."""
from fractions import Fraction as F

PARAMS = {'sign': 1}                            # sign · (2x³ − 3x²)
ANSWER = '1'
VARIANTS = [{'sign': -1}]


def solve(sign=1):
    return '1' if sign > 0 else '2'


def check(sign=1):
    def steps(a, b):
        v = [sign * (2 * x ** 3 - 3 * x * x) for x in (F(k, 20) for k in range(20 * a, 20 * b + 1))]
        return {(q > p) - (q < p) for p, q in zip(v, v[1:])}
    low, high = steps(0, 1), steps(1, 3)
    truth = (low == {-1} and high == {1}, low == {1} and high == {-1}, low | high == {-1}, low | high == {1})
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)

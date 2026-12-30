"""ข้อ 28 — On (0, 1) 2⁻ˣ falls and x/√2 rises from 0 to 0.707 > 1/2: one solution; elsewhere there is none.

``check`` counts sign changes; op is the sign between |x + 1| and |x − 1|."""
from math import sqrt

PARAMS = {'op': -1}
ANSWER = 1
VARIANTS = [{'op': 1}]


def solve(op=-1):
    # op = 1: the right side is 1/√2 on [−1, 1], reached at ±1/2, and larger outside
    return 1 if op < 0 else 2


def check(op=-1):
    def g(x):
        return 2 ** -abs(x) - (abs(x + 1) + op * abs(x - 1)) / (2 * sqrt(2))
    v = [g(j / 50 + 0.007) for j in range(-3000, 3001)]
    return sum(a * b < 0 for a, b in zip(v, v[1:]))

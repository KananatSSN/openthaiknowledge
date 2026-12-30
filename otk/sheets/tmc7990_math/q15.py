"""ข้อ 15 — The left side is 4/((x + 1)(x + 9)) and the right side 1/((x + 1)(x + 9)): never equal.

``check`` looks for zeros and sign changes between the poles; c is taken away from the 9 on the right side."""
from fractions import Fraction

PARAMS = {'c': 0}
ANSWER = 0
VARIANTS = [{'c': 7}]


def solve(c=0):
    # right side 1/(x² + 10x + 9 − c): x² + 10x + 9 = 4c/3
    if c == 0:
        return 0
    d = 64 + 16 * c / 3
    return 2 if d > 0 else 0


def check(c=0):
    def f(x):
        ds = (x * x + 4 * x + 3, x * x + 8 * x + 15, x * x + 12 * x + 35, x * x + 16 * x + 63, x * x + 10 * x + 9 - c)
        if 0 in ds:
            return None
        return sum(1 / d for d in ds[:4]) - 1 / ds[4]
    count, last = 0, None
    for k in range(-30 * 64, 20 * 64):
        x = Fraction(k, 64) + Fraction(1, 1000)
        v = f(x)
        if v is not None and last is not None and v * last < 0 and abs(v) < 1 and abs(last) < 1:
            count += 1
        last = v
    return count

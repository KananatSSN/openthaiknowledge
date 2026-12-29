"""ข้อ 3 — c = 3, d = −1, a = −2 and b = 3.

``check`` tries whole entries."""
from itertools import product

PARAMS = {'R': ((1, 2), (3, -1))}
ANSWER = 3
VARIANTS = [{'R': ((4, 2), (3, -1))}, {'R': ((1, 2), (0, 5))}]


def solve(R=((1, 2), (3, -1))):
    return sum(R[0])                            # the top row of the product is (a + c, b + d)


def check(R=((1, 2), (3, -1))):
    out, = [a + b + c + d for a, b, c, d in product(range(-9, 10), repeat=4) if ((a + c, b + d), (c, d)) == R]
    return out

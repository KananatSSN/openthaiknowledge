"""ข้อ 22 — The mean is x + 8/(3(x + 1)) = 49/9 for x = 5.

``check`` lists the balls; m is the mean."""
from fractions import Fraction

PARAMS = {'m': (49, 9)}
ANSWER = 5
VARIANTS = [{'m': (134, 21)}]


def solve(m=(49, 9)):
    return m[0] // m[1]


def check(m=(49, 9)):
    for x in range(3, 9):
        balls = [k for k in (x - 2, x, x + 2) for _ in range(k + 1)]
        if Fraction(sum(balls), len(balls)) == Fraction(*m):
            return x
    return None


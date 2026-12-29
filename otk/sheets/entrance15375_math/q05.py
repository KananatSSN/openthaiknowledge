"""ข้อ 5 — highest + lowest = 720 − 582 = 138 and (highest − lowest)/138 = 10/23, so the difference is 60.

``check`` tries every pair of whole scores."""
from fractions import Fraction

PARAMS = {'n': 10, 'mean': 72, 'middle': 582, 'coef': (10, 23)}
ANSWER = 60
VARIANTS = [{'coef': (7, 23)}, {'middle': 590, 'coef': (3, 13)}]


def solve(n=10, mean=72, middle=582, coef=(10, 23)):
    return Fraction(*coef) * (n * mean - middle)


def check(n=10, mean=72, middle=582, coef=(10, 23)):
    (gap,) = [hi - lo for hi in range(1, 201) for lo in range(hi)
              if hi + lo + middle == n * mean and (hi - lo) * coef[1] == coef[0] * (hi + lo)]
    return gap

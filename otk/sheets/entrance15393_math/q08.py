"""ข้อ 8 — A = {4, 12}; x^(1/4) = 3 gives B = {81}; the sums are 85 and 93.

``check`` tries whole numbers in both equations."""
from math import sqrt

PARAMS = {'c': 6}
ANSWER = '2'
VARIANTS = [{'c': 2}]
_S = ({97}, {85, 93}, {20, 28}, {20, 28, 85, 93})


def solve(c=6):
    b = ((1 + sqrt(1 + 4 * c)) / 2) ** 4
    return str(_S.index({4 + b, 12 + b}) + 1)


def check(c=6):
    A = [x for x in range(3, 400) if abs(sqrt(2 * x + 1) - sqrt(x - 3) - 2) < 1e-12]
    B = [x for x in range(400) if abs(sqrt(x) - sqrt(sqrt(x)) - c) < 1e-12]
    return str(_S.index({a + b for a in A for b in B}) + 1)

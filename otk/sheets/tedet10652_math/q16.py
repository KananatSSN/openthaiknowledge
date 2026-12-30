"""ข้อ 16 — Two are above 1 and two below. The answer is the option number.

``check`` multiplies crosswise; o lists the options."""
from fractions import Fraction

PARAMS = {'o': [((4, 3), (9, 8), (3, 4), (6, 7)), ((4, 3), (9, 8), (6, 7), (3, 4)), ((9, 8), (6, 7), (4, 3), (3, 4)), ((9, 8), (6, 7), (3, 4), (4, 3)), ((9, 8), (4, 3), (6, 7), (3, 4))]}
ANSWER = 2
VARIANTS = [{'o': [((4, 3), (9, 8), (6, 7), (3, 4)), ((9, 8), (6, 7), (4, 3), (3, 4)), ((9, 8), (6, 7), (3, 4), (4, 3)), ((9, 8), (4, 3), (6, 7), (3, 4)), ((4, 3), (9, 8), (3, 4), (6, 7))]}]


def solve(o=[((4, 3), (9, 8), (3, 4), (6, 7)), ((4, 3), (9, 8), (6, 7), (3, 4)), ((9, 8), (6, 7), (4, 3), (3, 4)), ((9, 8), (6, 7), (3, 4), (4, 3)), ((9, 8), (4, 3), (6, 7), (3, 4))]):
    good = [k for k, t in enumerate(o, 1) if [Fraction(*x) for x in t] == sorted((Fraction(*x) for x in t), reverse=True)]
    assert len(good) == 1
    return good[0]


def check(o=[((4, 3), (9, 8), (3, 4), (6, 7)), ((4, 3), (9, 8), (6, 7), (3, 4)), ((9, 8), (6, 7), (4, 3), (3, 4)), ((9, 8), (6, 7), (3, 4), (4, 3)), ((9, 8), (4, 3), (6, 7), (3, 4))]):
    return next(k for k, t in enumerate(o, 1) if all(a * d > c * b for (a, b), (c, d) in zip(t, t[1:])))


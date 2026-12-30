"""ข้อ 14 — 264/352 = 3/4. The answer is the option number.

``check`` tests all fractions with small terms; o lists the frequencies."""
from fractions import Fraction

PARAMS = {'o': [(264, 297), (264, 352), (297, 352), (352, 495), (396, 440)]}
ANSWER = 2
VARIANTS = [{'o': [(264, 352), (297, 352), (352, 495), (396, 440), (264, 297)]}]


def solve(o=[(264, 297), (264, 352), (297, 352), (352, 495), (396, 440)]):
    return next(k for k, (a, b) in enumerate(o, 1) if Fraction(a, b).denominator < 7)


def check(o=[(264, 297), (264, 352), (297, 352), (352, 495), (396, 440)]):
    return next(k for k, (a, b) in enumerate(o, 1) if any(a * d == b * n for d in range(1, 7) for n in range(1, d)))


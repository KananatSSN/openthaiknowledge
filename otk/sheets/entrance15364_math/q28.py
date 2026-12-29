"""ข้อ 28 — f(x) on the right is (a + 1)/a and √(f²) on the left is a/(a + 2): the difference (3a + 2)/(a(a + 2)) makes a = 3.

``check`` takes values just beside whole a."""
from math import sqrt

PARAMS = {'top': 11}
ANSWER = 3
VARIANTS = [{'top': 17}, {'top': 5}]


def solve(top=11):
    return (top - 2) / 3


def check(top=11):
    def f(x, a):
        return x / (x + 2) if x < a else (x + 1) / x
    h = 1e-9
    return next(a for a in range(1, 100) if abs(f(sqrt(a + h) ** 2, a) - sqrt(f(a - h, a) ** 2) - top / (a * (a + 2))) < 1e-7)

"""ข้อ 34 — By symmetry f(2) = f(1/2) = 2k/35 = π, so k = 35π/2, f(1) = k/14 = 5π/4 and cos f(1) = −√2/2.

``check`` solves the pairs of equations; f(2) = π · num/den."""
from math import cos, pi

PARAMS = {'num': 1, 'den': 1}
ANSWER = -(2 ** 0.5) / 2
VARIANTS = [{'num': 4, 'den': 5}]


def solve(num=1, den=1):
    k = pi * num / den * 7 * 5 / 2
    return cos(k / 2 / 7)


def check(num=1, den=1):
    def f(x, k):
        # 3u + 4v = r(x), 4u + 3v = r(1/x)
        r, s = k * x / (x * x + 1), k / x / (1 / x ** 2 + 1)
        return (3 * r - 4 * s) / (9 - 16)
    k = pi * num / den / f(2, 1)
    return cos(f(1, k))

"""ข้อ 18 — f(x) = kx(1 − x) with f′(0) = k = √3 (the slope of AC). The area is k/6 = √3/6.

C is (½, ``height``). ``check`` adds thin strips under the parabola fitted to the tangents."""
import math

PARAMS = {'height': math.sqrt(3) / 2}
ANSWER = math.sqrt(3) / 6
TOL = 1e-6
VARIANTS = [{'height': 3}, {'height': 0.5}, {'height': 1.2}]


def solve(height):
    return height / 3


def check(height):
    # the tangents at A and B meet at C, so f(½) is half-way between the chord AB and C
    p = height / 2
    f = lambda x: 4 * p * x * (1 - x)
    h = 1e-6
    assert abs(f(h) / h - 2 * height) < 1e-4 and abs(f(1 - h) / h - 2 * height) < 1e-4
    n = 2000
    return sum(f((k + 0.5) / n) for k in range(n)) / n

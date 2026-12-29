"""ข้อ 50 — a/b is a complex cube root of 1, so a/(a + b) = −ω², b/(a + b) = −ω; the terms repeat 1, −1, −2, −1, 1, 2: 200.

``check`` adds the powers."""
from math import sqrt

PARAMS = {'n': 2547}
ANSWER = 200
VARIANTS = [{'n': 2545}]


def solve(n=2547):
    return -100 * sum((1, -1, -2, -1, 1, 2)[:n % 6])


def check(n=2547):
    w = complex(-0.5, sqrt(3) / 2)
    p, q = w / (w + 1), 1 / (w + 1)
    x, y, total = 1, 1, 0
    for _ in range(n):
        x, y = x * p, y * q
        total += x + y
    assert abs(total.imag) < 1e-9
    return -100 * total.real

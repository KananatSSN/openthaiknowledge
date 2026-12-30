"""ข้อ 26 — x³ − 1 = 1, so x³ = 2, x⁶ = 4 and the value is 4 + 4 = 8.

``check`` finds a root that is not real by iteration; k is the 16."""
PARAMS = {'k': 16}
ANSWER = 8
VARIANTS = [{'k': 4}]


def solve(k=16):
    return 4 + k / 4


def check(k=16):
    x = complex(-0.5, 1)
    for _ in range(100):
        g = (x * x + x + 1) * (x - 1) - 1
        x -= g / (3 * x * x)
    assert abs(x.imag) > 0.5 and abs(x * x + x + 1 - 1 / (x - 1)) < 1e-9
    return round((x ** 6 + k / x ** 6).real, 9)

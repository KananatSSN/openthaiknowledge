"""ข้อ 24 — as x + y + z = 0, each sum of sines is −4 times a product of sines of halves: one number is a multiple of 4 and one of 6.

A number that is both can only be 0 here. The best is 8, −6 and −2: 96. ``bound`` is the 9 (at most 12). ``check`` tests a grid of
quarters."""
import math

PARAMS = {'bound': 9}
ANSWER = 96
VARIANTS = [{'bound': 5}, {'bound': 7}, {'bound': 11}]


def solve(bound):
    best = 0                                              # with a 0 among them
    for x in range(-8, 9, 4):
        for y in range(-6, 7, 6):
            if max(abs(x), abs(y), abs(x + y)) < bound:
                best = max(best, -x * y * (x + y))
    return best


def check(bound):
    s = lambda v, m: math.sin(math.pi * v / m)
    best = None
    for i in range(-4 * bound + 1, 4 * bound):
        for j in range(-4 * bound + 1, 4 * bound):
            x, y = i / 4, j / 4
            z = -x - y
            if abs(z) < bound and all(abs(s(x, m) + s(y, m) + s(z, m)) < 1e-9 for m in (2, 3)):
                best = x * y * z if best is None else max(best, x * y * z)
    return best

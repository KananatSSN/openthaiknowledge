"""ข้อ 3 — 2.7 · 10ⁿ = 27 · 10ⁿ⁻¹, so n − 1 must be a multiple of 3: n = 16.

``check`` takes the cube roots; first is the largest exponent."""
PARAMS = {'first': 17}
ANSWER = 16
VARIANTS = [{'first': 20}]


def solve(first=17):
    return next(n for n in range(first, first - 4, -1) if (n - 1) % 3 == 0)


def check(first=17):
    for n in range(first, first - 4, -1):
        v = 27 * 10 ** (n - 1)
        r = round(v ** (1 / 3))
        if any((r + d) ** 3 == v for d in range(-2, 3)):
            return n


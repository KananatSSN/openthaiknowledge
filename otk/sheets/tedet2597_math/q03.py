"""ข้อ 3 — 256³² = 2²⁵⁶, so x = ±2.

``check`` tests the integers; e is the 32."""
PARAMS = {'e': 32}
ANSWER = 8
VARIANTS = [{'e': 64}]


def solve(e=32):
    return 2 * 2 ** (2 * 8 * e // 256)


def check(e=32):
    return sum(x * x for x in range(-300, 301) if x ** 256 == 256 ** e)


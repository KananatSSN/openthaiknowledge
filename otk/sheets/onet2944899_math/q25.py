"""ข้อ 25 — The triangles are similar with 6 : 10, so AC = 24 · 6/16 = 9.

``check`` lets C move; ae is the 24."""
PARAMS = {'ae': 24}
ANSWER = 9
VARIANTS = [{'ae': 32}]


def solve(ae=24):
    return ae * 6 / 16


def check(ae=24):
    return next(x / 10 for x in range(1, 10 * ae) if x * 10 == (10 * ae - x) * 6)

"""ข้อ 35 — h = b − 2 and bh/2 = 24 give b² − 2b − 48 = 0, so b = 8 (option 2).

The answer is the base for gap g and area A. ``check`` tries b."""

PARAMS = {'g': 2, 'A': 24}
ANSWER = 8
VARIANTS = [{'A': 40}, {'g': 4, 'A': 30}, {'g': 3, 'A': 27}]


def solve(g=2, A=24):
    import math
    v = (g + math.sqrt(g * g + 8 * A)) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(g=2, A=24):
    for b in range(1, 10000):
        if b * (b - g) == 2 * A:
            return b
    return None

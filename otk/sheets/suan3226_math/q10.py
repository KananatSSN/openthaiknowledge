"""ข้อ 10 — 120 baht buys 15 + 10 + 8 = 33 pieces.

The answer is the total pieces. ``check`` steps through multiples."""

PARAMS = {'p': (8, 12, 15)}
ANSWER = 33
VARIANTS = [{'p': (8, 12, 18)}, {'p': (6, 10)}, {'p': (9, 12, 15)}]


def solve(p=(8, 12, 15)):
    import math
    m = math.lcm(*p)
    return sum(m // x for x in p)


def check(p=(8, 12, 15)):
    m = next(m for m in range(1, 10 ** 5) if all(m % x == 0 for x in p))
    return sum(m // x for x in p)

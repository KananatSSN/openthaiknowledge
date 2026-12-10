"""ข้อ 9 — equal spend on items at 8, 12 and 15 baht: at least ค.ร.น. = 120 baht each.

The answer is the spend per kind. ``check`` steps through multiples."""

PARAMS = {'p': (8, 12, 15)}
ANSWER = 120
VARIANTS = [{'p': (8, 12, 18)}, {'p': (6, 10)}, {'p': (9, 12, 15)}]


def solve(p=(8, 12, 15)):
    import math
    return math.lcm(*p)


def check(p=(8, 12, 15)):
    return next(m for m in range(1, 10 ** 5) if all(m % x == 0 for x in p))

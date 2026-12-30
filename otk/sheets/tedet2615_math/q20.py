"""ข้อ 20 — 65 juices and 84 fizzy drinks.

``check`` works with all drinks together; b is the 63 bottles."""
PARAMS = {'b': 63}
ANSWER = 19
VARIANTS = [{'b': 58}]


def solve(b=63):
    juice = 32 + 16 + (54 - 37)
    fizzy = 0 + (b - 16) + 37
    return abs(fizzy - juice)


def check(b=63):
    every = 32 + b + 54
    juice = next(v for v in range(every) if v - 32 - 16 + 37 == 54)
    return abs(every - 2 * juice)


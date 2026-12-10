"""ข้อ 19 — 12 bicycles and tricycles with 29 wheels: 2x + 3y = 29, x + y = 12, so 5 tricycles (option 2).

The answer is the tricycle count. ``check`` tries every split.
"""

PARAMS = {"n": 12, "wheels": 29}
ANSWER = 5
VARIANTS = [{"wheels": 30}, {"n": 20, "wheels": 50}, {"wheels": 24}]


def solve(n=12, wheels=29):
    return wheels - 2 * n


def check(n=12, wheels=29):
    hits = [y for y in range(n + 1) if 2 * (n - y) + 3 * y == wheels]
    return hits[0] if hits else None

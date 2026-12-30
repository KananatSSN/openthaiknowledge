"""ข้อ 7 — 6 + 4.

``check`` counts the centimetre steps; b is the right end 13 of B."""
PARAMS = {'b': 13}
ANSWER = 10
VARIANTS = [{'b': 15}]


def solve(b=13):
    return (16 - 10) + (b - 9)


def check(b=13):
    return len(range(10, 16)) + len(range(9, b))


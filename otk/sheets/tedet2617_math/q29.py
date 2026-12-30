"""ข้อ 29 — 5 + 180 + 33.

``check`` writes the numbers one after the other; b is the 110."""
PARAMS = {'b': 110}
ANSWER = 218
VARIANTS = [{'b': 120}]


def solve(b=110):
    return (9 - 5 + 1) + 90 * 2 + (b - 99) * 3


def check(b=110):
    return len(''.join(map(str, range(5, b + 1))))


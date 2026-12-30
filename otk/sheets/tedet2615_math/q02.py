"""ข้อ 2 — 17 + 18.

``check`` takes all plants from all seeds; g is the 19 basil plants."""
PARAMS = {'g': 19}
ANSWER = 35
VARIANTS = [{'g': 22}]


def solve(g=19):
    return (36 - g) + (25 - 7)


def check(g=19):
    return 36 + 25 - (g + 7)


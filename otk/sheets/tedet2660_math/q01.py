"""ข้อ 1 — Two ends for each stick.

``check`` marks the ends of every stick; n is the 12 sticks."""
PARAMS = {'n': 12}
ANSWER = 24
VARIANTS = [{'n': 15}]


def solve(n=12):
    return 2 * n


def check(n=12):
    return len({(stick, side) for stick in range(n) for side in ('left', 'right')})


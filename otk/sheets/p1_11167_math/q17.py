"""ข้อ 17 — 5 horses × 4 legs + 3 ducks × 2 legs = 26 legs.

The answer is 4 × four-legged + 2 × two-legged. ``check`` counts animal by animal."""

PARAMS = {'four': 5, 'two': 3}
ANSWER = 26
VARIANTS = [{'four': 7}, {'two': 6}, {'four': 2, 'two': 9}]


def solve(four=5, two=3):
    return 4 * four + 2 * two


def check(four=5, two=3):
    t = 0
    for _ in range(four):
        t += 4
    for _ in range(two):
        t += 2
    return t

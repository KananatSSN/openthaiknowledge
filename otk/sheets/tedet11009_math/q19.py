"""ข้อ 19 — 4500 m give 450 and one more for the air.

``check`` dives in steps of 10 m; t is the 3 s."""
PARAMS = {'t': 3}
ANSWER = 451
VARIANTS = [{'t': 2}]


def solve(t=3):
    return 150 * t + 1


def check(t=3):
    deep, p = 0, 1
    while deep < 1500 * t:
        deep, p = deep + 10, p + 1
    return p


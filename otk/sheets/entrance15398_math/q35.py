"""ข้อ 35 — 4 down, then each bounce goes up and down: 4 + 2·3/(1 − 3/4) = 28.

``check`` follows the ball."""
PARAMS = {'r': 0.75}
ANSWER = 28
VARIANTS = [{'r': 0.5}]


def solve(r=0.75):
    return 4 + 2 * 4 * r / (1 - r)


def check(r=0.75):
    way, h = 0, 4
    while h > 1e-13:
        way += h
        h *= r
        way += h
    return way

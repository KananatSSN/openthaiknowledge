"""ข้อ 1 — 83 − 63.

``check`` tries x; r is the result."""
PARAMS = {'r': 21}
ANSWER = 20
VARIANTS = [{'r': 19}]


def solve(r=21):
    return 83 - 3 * r


def check(r=21):
    return next(x for x in range(84) if (83 - x) == r * 3)


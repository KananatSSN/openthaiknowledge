"""ข้อ 29 — 440π before, and two holes add 44π: 220/44.

``check`` adds holes until it is enough; r is the 10."""
PARAMS = {'r': 10}
ANSWER = 5
VARIANTS = [{'r': 8}]


def solve(r=10):
    return -(-(r * r + 12 * r) // 44)


def check(r=10):
    first = 2 * r * r + 24 * r
    t = 0
    while first + 2 * t * (24 - 2) < 1.5 * first:
        t += 1
    return t


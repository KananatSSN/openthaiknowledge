"""ข้อ 20 — 36 km − 32 km.

``check`` compares hour by hour; r lists the speeds of Robert."""
PARAMS = {'r': (8, 6, 12, 10)}
ANSWER = 4
VARIANTS = [{'r': (8, 6, 12, 12)}]


def solve(r=(8, 6, 12, 10)):
    return sum(r) - (6 + 10 + 8 + 8)


def check(r=(8, 6, 12, 10)):
    ahead = 0
    for a, b in zip(r, (6, 10, 8, 8)):
        ahead += a - b
    return ahead


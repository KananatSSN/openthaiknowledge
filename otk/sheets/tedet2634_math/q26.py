"""ข้อ 26 — 1 + 2 + … + 10.

``check`` builds the stairs column by column; n is the 10 steps."""
PARAMS = {'n': 10}
ANSWER = 55
VARIANTS = [{'n': 7}]


def solve(n=10):
    return n * (n + 1) // 2


def check(n=10):
    cubes = {(x, z) for x in range(n) for z in range(n) if z <= x}
    return len(cubes)


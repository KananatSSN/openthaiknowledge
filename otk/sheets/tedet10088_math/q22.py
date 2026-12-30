"""ข้อ 22 — 8a + 2b < 25 gives 6 + 4 pairs.

``check`` tests the vertex for all pairs; m is the 6."""
PARAMS = {'m': 6}
ANSWER = 10
VARIANTS = [{'m': 3}]


def solve(m=6):
    return sum(max(0, min(m, (24 - 8 * a) // 2)) for a in range(1, m + 1))


def check(m=6):
    n = 0
    for a in range(1, m + 1):
        for b in range(1, m + 1):
            y = min(x * x - 10 * x + 8 * a + 2 * b for x in range(11))
            n += y < 0
    return n


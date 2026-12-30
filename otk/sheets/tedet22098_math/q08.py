"""ข้อ 8 — Only at 15:00 the ground is warmer, 23 against 22.

``check`` compares the graphs; g lists the ground temperatures."""
PARAMS = {'g': (5, 9, 16, 22, 23, 19, 12)}
ANSWER = 1
VARIANTS = [{'g': (5, 9, 16, 22, 24, 19, 12)}]


def solve(g=(5, 9, 16, 22, 23, 19, 12)):
    return max(a - b for a, b in zip(g, (12, 17, 21, 24, 22, 22, 18)))


def check(g=(5, 9, 16, 22, 23, 19, 12)):
    sea = (12, 17, 21, 24, 22, 22, 18)
    warmer = [k for k in range(7) if g[k] > sea[k]]
    return max(sum(1 for _ in range(sea[k], g[k])) for k in warmer)


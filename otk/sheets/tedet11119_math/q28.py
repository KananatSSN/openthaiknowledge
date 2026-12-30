"""ข้อ 28 — Chris misses two.

``check`` throws ring by ring; m lists the misses."""
PARAMS = {'m': [6, 7, 2, 5, 4]}
ANSWER = 76
VARIANTS = [{'m': [6, 7, 3, 5, 4]}]


def solve(m=[6, 7, 2, 5, 4]):
    return 100 - 12 * min(m)


def check(m=[6, 7, 2, 5, 4]):
    return max(sum(-2 if k < x else 10 for k in range(10)) for x in m)


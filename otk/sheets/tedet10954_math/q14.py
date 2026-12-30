"""ข้อ 14 — 14 right and 6 wrong.

``check`` marks question by question; r lists the right answers."""
PARAMS = {'r': [14, 8, 11]}
ANSWER = 110
VARIANTS = [{'r': [14, 16, 11]}]


def solve(r=[14, 8, 11]):
    return 15 * max(r) - 100


def check(r=[14, 8, 11]):
    return max(sum(10 if k < x else -5 for k in range(20)) for x in r)


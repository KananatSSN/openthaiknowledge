"""ข้อ 7 — 21 − 8.

``check`` compares every two days; w lists the masses."""
PARAMS = {'w': (13, 9, 21, 16, 14, 8)}
ANSWER = 13
VARIANTS = [{'w': (13, 9, 21, 16, 14, 10)}]


def solve(w=(13, 9, 21, 16, 14, 8)):
    return max(w) - min(w)


def check(w=(13, 9, 21, 16, 14, 8)):
    return max(a - b for a in w for b in w)


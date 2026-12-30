"""ข้อ 8 — 5.7 + 5 − 7.5 = 3.2.

``check`` finds the other two fruits first; w is the 5.7."""
PARAMS = {'w': 5.7}
ANSWER = 3.2
TOL = 1e-09
VARIANTS = [{'w': 5.2}]


def solve(w=5.7):
    return round(w + 5 - 7.5, 9)


def check(w=5.7):
    pomelo, melon = 7.5 - w, 7.5 - 5
    return round(7.5 - pomelo - melon, 9)


"""ข้อ 1 — 20 + 1 + 0.3 + 0.004 = 21.304.

``check`` adds thousandths; t is the 0.3 in tenths."""
PARAMS = {'t': 3}
ANSWER = 21.304
TOL = 1e-09
VARIANTS = [{'t': 7}]


def solve(t=3):
    return 21.004 + t / 10


def check(t=3):
    return (20000 + 1000 + 100 * t + 4) / 1000


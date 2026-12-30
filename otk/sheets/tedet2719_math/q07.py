"""ข้อ 7 — 16 − 3.

``check`` goes on from the filled lower cells; t is the last upper number."""
PARAMS = {'t': 16}
ANSWER = 13
VARIANTS = [{'t': 18}]


def solve(t=16):
    return t - 3


def check(t=16):
    low = {11: 8, 13: 10}                     # upper number: lower number, as printed
    step = low[13] - low[11]
    return low[13] + (t - 13) * step // 2


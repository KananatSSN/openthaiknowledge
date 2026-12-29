"""ข้อ 37 — 36 + 50 + 44 − 15 − 12 − 7 + 5 = 101.

``check`` fills in the seven regions."""
PARAMS = {'m': 36, 's': 50, 't': 44, 'ms': 15, 'ts': 12, 'mt': 7, 'all3': 5}
ANSWER = 101
VARIANTS = [{'all3': 6}, {'m': 40, 'ms': 20}]


def solve(m=36, s=50, t=44, ms=15, ts=12, mt=7, all3=5):
    return m + s + t - ms - ts - mt + all3


def check(m=36, s=50, t=44, ms=15, ts=12, mt=7, all3=5):
    two = [ms - all3, ts - all3, mt - all3]
    one = [m - two[0] - two[2] - all3, s - two[0] - two[1] - all3, t - two[1] - two[2] - all3]
    return sum(one) + sum(two) + all3

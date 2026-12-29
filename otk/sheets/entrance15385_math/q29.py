"""ข้อ 29 — (79 − 18.4 − 16.8 − 18.9)/0.3.

``check`` tries tenths of a mark."""
PARAMS = {'mean': 79}
ANSWER = 83
VARIANTS = [{'mean': 76}, {'mean': 82}]


def solve(mean=79):
    return (mean - 0.2 * 92 - 0.2 * 84 - 0.3 * 63) / 0.3


def check(mean=79):
    return next(k / 10 for k in range(1001) if 200 * 92 + 200 * 84 + 300 * 63 + 30 * k == 1000 * mean)

"""ข้อ 28 — 49.5 + 10 · (18 − 12)/8.

``check`` spreads the eight pupils evenly over the class and finds where 18 are below."""
PARAMS = {'below': 12, 'upto': 20}
ANSWER = 57
VARIANTS = [{'below': 13}, {'upto': 22}]


def solve(below=12, upto=20):
    return 49.5 + 10 * (18 - below) / (upto - below)


def check(below=12, upto=20):
    lo, hi = 49.5, 59.5
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if below + (upto - below) * (m - 49.5) / 10 < 18 else (lo, m)
    return lo

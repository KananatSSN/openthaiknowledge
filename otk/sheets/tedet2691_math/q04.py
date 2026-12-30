"""ข้อ 4 — 1,853 − 868.

``check`` counts up from the women; m is the number of men."""
PARAMS = {'m': 1853}
ANSWER = 985
VARIANTS = [{'m': 1753}]


def solve(m=1853):
    return m - 868


def check(m=1853):
    return len(range(868, m))


"""ข้อ 13 — 126, 237, 327 and 458.

``check`` sorts the numbers; b is the 597."""
PARAMS = {'b': 597}
ANSWER = 4
VARIANTS = [{'b': 400}]


def solve(b=597):
    return sum(v < b for v in (126, 597, 237, 656, 327, 458))


def check(b=597):
    row = sorted([126, 597, 237, 656, 327, 458, b])
    return row.index(b)


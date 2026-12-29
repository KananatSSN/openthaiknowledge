"""ข้อ 40 — 40, 40, 42, 46: mean 42 and variance (4 + 4 + 0 + 16)/4.

``check`` searches for the weights."""
PARAMS = {'med': 41}
ANSWER = 6
VARIANTS = [{'med': 42}]


def solve(med=41):
    v = (40, 40, 2 * med - 40, 46)
    return sum(x * x for x in v) / 4 - (sum(v) / 4) ** 2


def check(med=41):
    r = [(40, 40, c, d) for c in range(41, 80) for d in range(c, 80) if (40 + c) / 2 == med and d - 40 == 6]
    m = sum(r[0]) / 4
    return sum((x - m) ** 2 for x in r[0]) / 4 if len(r) == 1 else None

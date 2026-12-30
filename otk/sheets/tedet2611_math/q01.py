"""ข้อ 1 — 556 − 398.

``check`` counts up from the sold seats; s is the 398."""
PARAMS = {'s': 398}
ANSWER = 158
VARIANTS = [{'s': 412}]


def solve(s=398):
    return 556 - s


def check(s=398):
    return next(v for v in range(557) if s + v == 556)


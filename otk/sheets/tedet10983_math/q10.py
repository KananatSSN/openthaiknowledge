"""ข้อ 10 — 1,666 less the other three.

``check`` fills the table by columns; t is the total."""
PARAMS = {'t': 1666}
ANSWER = 288
VARIANTS = [{'t': 1700}]


def solve(t=1666):
    return t - 566 - 485 - 327


def check(t=1666):
    school_a = 566 + 485
    school_b = t - school_a
    return school_b - 327


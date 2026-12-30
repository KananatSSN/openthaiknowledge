"""ข้อ 15 — 35 = 5 · 7 is not a product of two throws.

``check`` lists all 36 throws; last is the last option."""
PARAMS = {'last': 35}
ANSWER = 35
VARIANTS = [{'last': 49}]


def solve(last=35):
    return next(v for v in (20, 25, 30, last) if not any(v % a == 0 and v // a <= 6 for a in range(1, 7)))


def check(last=35):
    seen = {a * b for a in range(1, 7) for b in range(1, 7)}
    return next(v for v in (20, 25, 30, last) if v not in seen)


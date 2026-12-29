"""ข้อ 36 — s = 0.3 m and 70 = m + s, so m = 70/1.3 and the total is 2,800.

``check`` tries whole totals."""
PARAMS = {'cv': 0.3}
ANSWER = 2800
VARIANTS = [{'cv': 0.4}, {'cv': 0.12}]


def solve(cv=0.3):
    return round(52 * 70 / (1 + cv), 6)


def check(cv=0.3):
    return next(t for t in range(1, 52 * 100) if abs((70 - t / 52) - cv * t / 52) < 1e-9)

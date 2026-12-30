"""ข้อ 5 — 80 = 3 · 25 + 1 · 5 + 0.

``check`` divides by 5 again and again; n is the 80."""
PARAMS = {'n': 80}
ANSWER = 310
VARIANTS = [{'n': 99}]


def solve(n=80):
    return n // 25 * 100 + n % 25 // 5 * 10 + n % 5


def check(n=80):
    return next(v for v in range(1000) if all(c in '01234' for c in str(v)) and int(str(v), 5) == n)


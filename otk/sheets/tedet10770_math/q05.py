"""ข้อ 5 — 12 and 54.

``check`` tries all numbers; n is the 6."""
PARAMS = {'n': 6}
ANSWER = 66
VARIANTS = [{'n': 7}]


def solve(n=6):
    return 2 * n + 9 * n


def check(n=6):
    fits = [a for a in range(1, 999) if any(a == b * n for b in range(2, 10))]
    return min(fits) + max(fits)


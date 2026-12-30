"""ข้อ 26 — Mangoes 5, 7 or 9.

``check`` tries the bananas; n is the number of pupils."""
PARAMS = {'n': 28}
ANSWER = 3
VARIANTS = [{'n': 27}]


def solve(n=28):
    return sum(4 < m < 10 and 4 + m + 10 + b + b + 3 == n for m in range(n) for b in range(n))


def check(n=28):
    return len([b for b in range(n) if n - 17 - 2 * b in (5, 6, 7, 8, 9)])


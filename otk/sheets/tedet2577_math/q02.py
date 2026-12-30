"""ข้อ 2 — 50 pupils without the 3 of the last group.

``check`` finds the number of pupils from the table; p is the 6 percent."""
PARAMS = {'p': 6}
ANSWER = 47
VARIANTS = [{'p': 10}]


def solve(p=6):
    return 50 - 50 * p // 100


def check(p=6):
    n = next(n for n in range(1, 999) if 100 * 1 == 2 * n and 100 * (5 - 1) == 8 * n and 100 * (15 - 5) == 20 * n)
    return next(A for A in range(36, n + 1) if 100 * (n - A) == p * n)


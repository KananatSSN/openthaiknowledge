"""ข้อ 30 — 45 coins of 5 baht and 36 of 2 baht.

``check`` looks at each coin of the square; n is the figure 9."""
PARAMS = {'n': 9}
ANSWER = 297
VARIANTS = [{'n': 6}]


def solve(n=9):
    return sum((2 * k - 1) * (5 if k % 2 else 2) for k in range(1, n + 1))


def check(n=9):
    return sum(2 if max(r, c) % 2 else 5 for r in range(n) for c in range(n))

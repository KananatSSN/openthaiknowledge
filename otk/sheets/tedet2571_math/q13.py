"""ข้อ 13 — The numbers are 8 more than the multiples of 105.

``check`` tests every number from 999 down; r is the remainder 1 of the division by 7."""
PARAMS = {'r': 1}
ANSWER = 953
VARIANTS = [{'r': 4}]


def solve(r=1):
    x = (2 * 35 * 2 + 3 * 21 + r * 15) % 105
    return x + (999 - x) // 105 * 105


def check(r=1):
    return next(n for n in range(999, 99, -1) if (n % 3, n % 5, n % 7) == (2, 3, r))


"""ข้อ 30 — three-digit numbers without a 0 number 9³ = 729; those with no 1 either number 8³ = 512; 217 have a 1.

The answer is how many L-digit numbers avoid 0 but contain the digit d. ``check`` tests every number."""

PARAMS = {'L': 3, 'd': 1}
ANSWER = 217
VARIANTS = [{'L': 2}, {'d': 7}, {'L': 4, 'd': 9}]


def solve(L=3, d=1):
    return 9 ** L - 8 ** L


def check(L=3, d=1):
    return sum(1 for n in range(10 ** (L - 1), 10 ** L) if '0' not in str(n) and str(d) in str(n))

"""ข้อ 25 — The sum is (n/2 − 1)/2.

``check`` adds the fractions; s is the sum."""
PARAMS = {'s': 15}
ANSWER = 62
VARIANTS = [{'s': 12}]


def solve(s=15):
    return 2 * (2 * s + 1)


def check(s=15):
    return next(n for n in range(4, 500, 2) if sum(range(2, n, 2)) == s * n)


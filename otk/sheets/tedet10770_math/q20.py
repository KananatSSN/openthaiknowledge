"""ข้อ 20 — The sum is (A − 1)/2.

``check`` adds the fractions; s is the sum."""
PARAMS = {'s': 10}
ANSWER = 21
VARIANTS = [{'s': 12}]


def solve(s=10):
    return 2 * s + 1


def check(s=10):
    return next(a for a in range(2, 999) if sum(range(1, a)) == s * a)


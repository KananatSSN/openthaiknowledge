"""ข้อ 17 — 10ⁿ − 1 = 9·11…1 must be divisible by 63, and the powers of 10 first come back to 1 at n = 6.

``d`` is the 7. ``check`` writes the numbers out."""
PARAMS = {'d': 7}
ANSWER = 6
VARIANTS = [{'d': 11}, {'d': 9}, {'d': 17}]


def solve(d):
    n, power = 1, 10
    while power % (9 * d) != 1:
        power = power * 10 % (9 * d)
        n += 1
    return n


def check(d):
    n = 1
    while int('1' * n) % d:
        n += 1
    return n

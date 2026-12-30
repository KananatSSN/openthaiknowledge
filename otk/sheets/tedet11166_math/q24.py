"""ข้อ 24 — 90 in the first and 90 in the second place.

``check`` writes all numbers; d is the number of decimal places."""
PARAMS = {'d': 3}
ANSWER = 180
VARIANTS = [{'d': 2}]


def solve(d=3):
    return (d - 1) * 9 * 10 ** (d - 2)


def check(d=3):
    return sum(str(n)[1:].count('0') for n in range(10 ** d + 1, 2 * 10 ** d) if n % 10)


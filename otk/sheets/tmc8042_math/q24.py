"""ข้อ 24 — b is 2 or 6, and a ≠ 0 has three values for each: 6 of the 100 pairs of digits, 3/50.

``check`` lists the pairs; d is the divisor."""
PARAMS = {'d': 12}
ANSWER = 3 / 50
VARIANTS = [{'d': 6}]


def solve(d=12):
    # d/3 decides the last digits, and the sum of digits fixes a up to a multiple of 3
    return 3 * sum((70 + b) % (d // 3) == 0 for b in range(10)) / 100


def check(d=12):
    return sum(a > 0 and int(f'{a}147{b}') % d == 0 for a in range(10) for b in range(10)) / 100

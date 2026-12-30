"""ข้อ 18 — b is 2 or 6 and the sum of the digits allows three values of a for each: 6 numbers.

``check`` lists the numbers; d is the divisor."""
PARAMS = {'d': 12}
ANSWER = 6
VARIANTS = [{'d': 6}]


def solve(d=12):
    return 3 * sum((70 + b) % (d // 3) == 0 for b in range(10))


def check(d=12):
    return sum(int(f'{a}147{b}') % d == 0 for a in range(1, 10) for b in range(10))

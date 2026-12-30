"""ข้อ 6 — Only the last three digits matter: 920 and 960 are multiples of 8, 930, 940 and 950 are not: two numbers.

``check`` divides the whole numbers; d is the divisor."""
PARAMS = {'d': 8}
ANSWER = 2
VARIANTS = [{'d': 4}]


def solve(d=8):
    return sum(n % d == 0 for n in (920, 930, 940, 950, 960))


def check(d=8):
    return sum(int(''.join(str(n) for n in range(t + 1, t + 11))) % d == 0 for t in (10, 20, 30, 40, 50))

"""ข้อ 21 — 19 cards have a 4.

``check`` looks at tens and units; d is the digit."""
PARAMS = {'d': 4}
ANSWER = 81
VARIANTS = [{'d': 1}]


def solve(d=4):
    return sum(str(d) not in str(n) for n in range(1, 101))


def check(d=4):
    return 100 - len({n for n in range(1, 101) if d in (n % 10, n // 10 % 10, n // 100)})


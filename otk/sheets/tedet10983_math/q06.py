"""ข้อ 6 — 0 to 4.

``check`` compares in thousandths; n is 5,943."""
PARAMS = {'n': 5943}
ANSWER = 5
VARIANTS = [{'n': 5961}]


def solve(n=5943):
    return sum(5901 + 10 * d < n for d in range(10))


def check(n=5943):
    return len([x for x in range(5900, n) if x % 10 == 1 and x // 100 == 59])


"""ข้อ 29 — the two-digit numbers above 70 with digit sum 15 are 78, 87 and 96: three (option 2).

The answer is how many two-digit numbers greater than `low` have digit sum `s`. ``check`` builds them from digit pairs."""

PARAMS = {'low': 70, 's': 15}
ANSWER = 3
VARIANTS = [{'low': 80}, {'s': 12}, {'low': 50, 's': 10}]


def solve(low=70, s=15):
    return sum(1 for n in range(low + 1, 100) if n // 10 + n % 10 == s)


def check(low=70, s=15):
    return sum(1 for t in range(1, 10) for o in range(10) if t + o == s and 10 * t + o > low)

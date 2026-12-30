"""ข้อ 21 — The place 50 counts the divisors of 50: 6.

``check`` adds the decimals exactly; n is the place 50."""
PARAMS = {'n': 50}
ANSWER = 6
VARIANTS = [{'n': 60}]


def solve(n=50):
    own = lambda m: sum(m % d == 0 for d in range(1, m + 1))
    return (own(n) + own(n + 1) // 10) % 10


def check(n=50):
    size = 10 ** (n + 30)
    total = sum(size // (10 ** d - 1) for d in range(1, n + 30))
    return total // 10 ** 30 % 10


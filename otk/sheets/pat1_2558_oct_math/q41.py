"""ข้อ 41 — (10 − a)(10 + b) = 100 with 10 − a < 10, so 10 − a is 1, 2, 4 or 5: 4 pairs.

10 is ``n``. ``check`` tries every a below n."""
PARAMS = {'n': 10}
ANSWER = 4
VARIANTS = [{'n': 12}, {'n': 7}, {'n': 30}]


def solve(n):
    return (sum(n * n % d == 0 for d in range(1, n * n + 1)) - 1) // 2


def check(n):
    # 1/b = 1/a − 1/n = (n − a)/(an)
    return sum(a * n % (n - a) == 0 for a in range(1, n))

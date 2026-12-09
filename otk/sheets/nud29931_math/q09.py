"""ข้อ 9 — five times a number is 20 more than 15: 5n = 35, n = 7 (option 1).

The answer is n. ``check`` tries n.
"""

PARAMS = {"k": 5, "base": 15, "more": 20}
ANSWER = 7
VARIANTS = [{"more": 30}, {"k": 3, "base": 10}, {"base": 0}]


def solve(k=5, base=15, more=20):
    return (base + more) // k if (base + more) % k == 0 else (base + more) / k


def check(k=5, base=15, more=20):
    return next(n for n in range(0, 10000) if k * n - base == more)

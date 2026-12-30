"""ข้อ 16 — 12000/800 + 5 = 20 bags for 700 each: 14000.

``check`` tries the number of bags; a is the 12000."""
PARAMS = {'a': 12000}
ANSWER = 14000
VARIANTS = [{'a': 13600}]


def solve(a=12000):
    return (a // 800 + 5) * 700


def check(a=12000):
    n = next(k for k in range(100) if 800 * k == a)
    return sum(700 for _ in range(n + 5))


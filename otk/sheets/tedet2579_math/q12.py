"""ข้อ 12 — 50 pupils: a = 23, b = 46 and c = 41.

``check`` fills in the table; p is the 16 percent."""
PARAMS = {'p': 16}
ANSWER = 110
VARIANTS = [{'p': 20}]


def solve(p=16):
    n = 50
    e = n * p // 100
    a = n - 2 - 6 - 10 - e - 1
    return a + 2 * a + 18 + a


def check(p=16):
    n = next(n for n in range(1, 500) if 100 * 2 == 4 * n and 100 * 6 == 12 * n and 100 * 1 == 2 * n)
    a = next(a for a in range(n) if 100 * (2 + 6 + a + 10 + 1) + p * n == 100 * n)
    return a + 100 * a / n + 2 + 6 + a + 10


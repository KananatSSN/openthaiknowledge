"""ข้อ 13 — 15a + 18b = 17(a + b) gives b = 2a, a ratio of 1 : 2 (option 3).

The answer is the reduced ratio (a, b) for prices p, q and mix price m. ``check`` tries small ratios."""

PARAMS = {'p': 15, 'q': 18, 'm': 17}
ANSWER = (1, 2)
VARIANTS = [{'m': 16}, {'p': 12, 'q': 20, 'm': 15}, {'p': 10, 'q': 25, 'm': 19}]


def solve(p=15, q=18, m=17):
    from math import gcd
    a, b = q - m, m - p
    g = gcd(a, b)
    return (a // g, b // g)


def check(p=15, q=18, m=17):
    from math import gcd
    for s in range(2, 200):
        for a in range(1, s):
            b = s - a
            if gcd(a, b) == 1 and p * a + q * b == m * (a + b):
                return (a, b)
    return None

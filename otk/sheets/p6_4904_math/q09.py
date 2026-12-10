"""ข้อ 9 — 25% = 25 : 100 = 1 : 4 (option 1).

The answer is the reduced ratio. ``check`` searches the smallest equal ratio."""

PARAMS = {'p': 25}
ANSWER = (1, 4)
VARIANTS = [{'p': 20}, {'p': 75}, {'p': 60}]


def solve(p=25):
    from math import gcd
    g = gcd(p, 100)
    return (p // g, 100 // g)


def check(p=25):
    for b in range(1, 101):
        for a in range(0, b + 1):
            if a * 100 == p * b:
                return (a, b)
    return None

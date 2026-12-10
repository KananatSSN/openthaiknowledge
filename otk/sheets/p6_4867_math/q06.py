"""ข้อ 6 — 5% = 5 : 100 = 1 : 20 (option 1).

The answer is the reduced ratio for p%. ``check`` searches the smallest equal ratio."""

PARAMS = {'p': 5}
ANSWER = (1, 20)
VARIANTS = [{'p': 25}, {'p': 4}, {'p': 40}]


def solve(p=5):
    from math import gcd
    g = gcd(p, 100)
    return (p // g, 100 // g)


def check(p=5):
    for b in range(1, 101):
        for a in range(0, b + 1):
            if a * 100 == p * b:
                return (a, b)
    return None

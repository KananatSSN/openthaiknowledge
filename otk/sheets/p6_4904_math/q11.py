"""ข้อ 11 — 4 baht of interest on every 100 is 100 : 4 = 25 : 1 (option 3).

The answer is the reduced (principal, interest). ``check`` reduces by search."""

PARAMS = {'r': 4}
ANSWER = (25, 1)
VARIANTS = [{'r': 5}, {'r': 2}, {'r': 8}]


def solve(r=4):
    from math import gcd
    g = gcd(100, r)
    return (100 // g, r // g)


def check(r=4):
    for s in range(2, 202):
        for a in range(1, s):
            b = s - a
            if a * r == b * 100:
                return (a, b)
    return None

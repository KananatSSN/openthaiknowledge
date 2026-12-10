"""ข้อ 2 — the largest equal pile size dividing 48, 84 and 60 is gcd = 12 = 3 × 2 × 2 (option 3).

The answer is the gcd. The item asks for the way to compute it; the answer records its value. ``check`` tries pile sizes from the top."""

PARAMS = {'counts': (48, 84, 60)}
ANSWER = 12
VARIANTS = [{'counts': (36, 54, 90)}, {'counts': (20, 30, 45)}, {'counts': (72, 96, 120)}]


def solve(counts=(48, 84, 60)):
    from math import gcd
    g = 0
    for c in counts:
        g = gcd(g, c)
    return g


def check(counts=(48, 84, 60)):
    for d in range(min(counts), 0, -1):
        if all(c % d == 0 for c in counts):
            return d
    return None

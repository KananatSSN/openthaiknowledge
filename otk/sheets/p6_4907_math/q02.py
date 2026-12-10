"""ข้อ 2 — the most pieces a plate dividing 48, 72 and 108 is gcd = 12 = 2 × 2 × 3 (option 3).

The answer is the gcd. The item asks for the number sentence; the answer records its value. ``check`` tries sizes from the top."""

PARAMS = {'counts': (48, 72, 108)}
ANSWER = 12
VARIANTS = [{'counts': (36, 60, 84)}, {'counts': (40, 100, 140)}, {'counts': (27, 45, 63)}]


def solve(counts=(48, 72, 108)):
    from math import gcd
    g = 0
    for c in counts:
        g = gcd(g, c)
    return g


def check(counts=(48, 72, 108)):
    for d in range(min(counts), 0, -1):
        if all(c % d == 0 for c in counts):
            return d
    return None

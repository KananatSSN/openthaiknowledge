"""ข้อ 1 — the longest equal piece dividing 72, 90 and 126 is gcd = 18 = 2 × 3 × 3 m (option 1).

The answer is the gcd. The item asks for the number sentence; the answer records its value. ``check`` tries lengths from the top."""

PARAMS = {'counts': (72, 90, 126)}
ANSWER = 18
VARIANTS = [{'counts': (48, 80, 112)}, {'counts': (30, 45, 75)}, {'counts': (64, 96, 160)}]


def solve(counts=(72, 90, 126)):
    from math import gcd
    g = 0
    for c in counts:
        g = gcd(g, c)
    return g


def check(counts=(72, 90, 126)):
    for d in range(min(counts), 0, -1):
        if all(c % d == 0 for c in counts):
            return d
    return None

"""ข้อ 7 — group 1: 5160/860 = 6 pupils. Group 2 has n with 6000/(n − 2) = 6000/n + 150, so n(n − 2) = 80 and n = 10: 16 pupils.

The answer is the class size. ``solve`` solves the quadratic; ``check`` tries every n."""

PARAMS = {'g1': (5160, 860), 'g2': 6000, 'moved': 2, 'extra': 150}
ANSWER = 16
VARIANTS = [{'g1': (4300, 860)}, {'extra': 250}, {'g2': 3000, 'extra': 125}]


def solve(g1=(5160, 860), g2=6000, moved=2, extra=150):
    import math
    k = 2 * g2 * 0 + g2 * moved / extra          # n(n − moved) = g2·moved/extra
    n = (moved + math.sqrt(moved * moved + 4 * k)) / 2
    return g1[0] // g1[1] + round(n) if abs(n - round(n)) < 1e-9 else None


def check(g1=(5160, 860), g2=6000, moved=2, extra=150):
    for n in range(moved + 1, 1000):
        if g2 * n == g2 * (n - moved) + extra * n * (n - moved):
            return g1[0] // g1[1] + n
    return None

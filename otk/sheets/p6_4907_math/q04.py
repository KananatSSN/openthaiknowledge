"""ข้อ 4 — the least equal spend on fruit at 25, 60 and 75 baht is lcm = 300 = 3 × 4 × 5 × 5 baht (option 1).

The answer is the lcm. The item asks for the number sentence; the answer records its value. ``check`` steps baht by baht."""

PARAMS = {'periods': (25, 60, 75)}
ANSWER = 300
VARIANTS = [{'periods': (20, 30, 45)}, {'periods': (15, 35, 42)}, {'periods': (12, 18, 40)}]


def solve(periods=(25, 60, 75)):
    from math import gcd
    m = 1
    for c in periods:
        m = m * c // gcd(m, c)
    return m


def check(periods=(25, 60, 75)):
    t = 1
    while not all(t % c == 0 for c in periods):
        t += 1
    return t

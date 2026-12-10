"""ข้อ 3 — laps of 30, 45 and 60 minutes meet again after lcm = 180 = 2 × 2 × 3 × 3 × 5 minutes (option 2).

The answer is the lcm. The item asks for the number sentence; the answer records its value. ``check`` steps minute by minute."""

PARAMS = {'periods': (30, 45, 60)}
ANSWER = 180
VARIANTS = [{'periods': (20, 30, 45)}, {'periods': (12, 16, 24)}, {'periods': (25, 40, 50)}]


def solve(periods=(30, 45, 60)):
    from math import gcd
    m = 1
    for c in periods:
        m = m * c // gcd(m, c)
    return m


def check(periods=(30, 45, 60)):
    t = 1
    while not all(t % c == 0 for c in periods):
        t += 1
    return t

"""ข้อ 4 — chirps every 10, 15 and 20 seconds coincide again after lcm = 60 = 5 × 2 × 3 × 2 seconds (option 3).

The answer is the lcm. The item asks for the way to compute it; the answer records its value. ``check`` steps second by second."""

PARAMS = {'periods': (10, 15, 20)}
ANSWER = 60
VARIANTS = [{'periods': (6, 8, 12)}, {'periods': (14, 21, 6)}, {'periods': (4, 10, 25)}]


def solve(periods=(10, 15, 20)):
    from math import gcd
    m = 1
    for c in periods:
        m = m * c // gcd(m, c)
    return m


def check(periods=(10, 15, 20)):
    t = 1
    while not all(t % c == 0 for c in periods):
        t += 1
    return t

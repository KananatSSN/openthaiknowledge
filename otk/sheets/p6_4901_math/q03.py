"""ข้อ 3 — alarms every 15, 30 and 60 minutes first ring together after lcm = 60 = 3 × 5 × 2 × 2 minutes (option 4).

The answer is the lcm. The item asks for the way to compute it; the answer records its value. ``check`` steps minute by minute."""

PARAMS = {'periods': (15, 30, 60)}
ANSWER = 60
VARIANTS = [{'periods': (12, 18, 30)}, {'periods': (8, 12, 20)}, {'periods': (9, 15, 25)}]
NOTE = 'The alarms start together, as the key assumes.'


def solve(periods=(15, 30, 60)):
    from math import gcd
    m = 1
    for c in periods:
        m = m * c // gcd(m, c)
    return m


def check(periods=(15, 30, 60)):
    t = 1
    while not all(t % c == 0 for c in periods):
        t += 1
    return t

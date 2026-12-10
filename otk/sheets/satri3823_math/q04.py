"""ข้อ 4 — they meet at the start every ค.ร.น.(30, 24, 12) = 120 s, when Meena (24 s a lap) has run 5 laps.

The answer is Meena's laps. ``check`` steps second by second."""

PARAMS = {'t': (30, 24, 12), 'who': 1}
ANSWER = 5
VARIANTS = [{'who': 0}, {'t': (30, 20, 12)}, {'t': (18, 24, 12), 'who': 2}]


def solve(t=(30, 24, 12), who=1):
    import math
    return math.lcm(*t) // t[who]


def check(t=(30, 24, 12), who=1):
    s = 1
    while any(s % x for x in t):
        s += 1
    return s // t[who]

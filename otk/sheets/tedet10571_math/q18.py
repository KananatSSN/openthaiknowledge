"""ข้อ 18 — 3√3a²/8 = 6√3 gives a = 4 and DC = 2√3. The answer is the option number.

``check`` computes with coordinates; k is the 6 of 6√3."""
from math import hypot, radians, sqrt, tan

PARAMS = {'k': 6}
ANSWER = 2
VARIANTS = [{'k': 13.5}]


def solve(k=6):
    return {4.0: 2, 6.0: 4}[sqrt(8 * k / 3)]


def check(k=6):
    ok = []
    for i, (u, v) in enumerate(((2, 2), (2, 3), (3, 2), (3, 3), (4, 2)), 1):
        dc = u * sqrt(v)
        oc = dc / tan(radians(60))
        a = hypot(oc, dc)
        p = ((oc, 0), (a, 0), (a, 2 * dc), (oc, dc))
        area = abs(sum(s[0] * t[1] - s[1] * t[0] for s, t in zip(p, p[1:] + p[:1]))) / 2
        ok += [i] * (abs(area - k * sqrt(3)) < 1e-9 and abs(2 * oc - a) < 1e-9)
    return ok[0] if len(ok) == 1 else None


"""ข้อ 3 — 29 + 56 + 56 = 141 cm (option 3).

The answer is the perimeter. ``check`` adds the sides in a loop."""

PARAMS = {'base': 29, 'leg': 56}
ANSWER = 141
VARIANTS = [{'leg': 40}, {'base': 30}, {'base': 12, 'leg': 9}]


def solve(base=29, leg=56):
    return base + 2 * leg


def check(base=29, leg=56):
    t = 0
    for s in (base, leg, leg):
        t += s
    return t

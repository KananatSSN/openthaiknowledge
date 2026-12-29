"""ข้อ 6 — −3 ≤ x ≤ 2 for f and x > −3 for g.

``check`` tests many numbers."""
PARAMS = {'both': False}                        # g = 1/√((x + 3)(2 − x)) when true
ANSWER = '4'
VARIANTS = [{'both': True}]


def solve(both=False):
    return '3' if both else '4'


def check(both=False):
    xs = [i / 4 for i in range(-24, 25)]
    dom = {x for x in xs if (3 + x) * (2 - x) >= 0 and (x + 3) * (2 - x if both else 1) > 0}
    said = (lambda x: False, lambda x: x <= 2, lambda x: -3 < x < 2, lambda x: -3 < x <= 2)
    return ', '.join(str(i) for i, s in enumerate(said, 1) if {x for x in xs if s(x)} == dom)

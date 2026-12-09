"""ข้อ 1 — the first line leaves the upper parallel at 180° − 128° = 52°; turning back through the 22° apex, the second line meets the
lower parallel at 52° + 22° = 74°.

The answer is x. ``check`` follows direction vectors."""

PARAMS = {'a': 128.0, 'apex': 22.0}
ANSWER = 74.0
VARIANTS = [{'a': 120.0}, {'apex': 30.0}, {'a': 140.0, 'apex': 15.0}]
TOL = 1e-9


def solve(a=128.0, apex=22.0):
    return 180 - a + apex


def check(a=128.0, apex=22.0):
    import math
    h1 = 180 - a                                   # first line's heading
    h2 = h1 + 180 + apex                           # second line, leaving the apex downwards
    d = (math.cos(math.radians(h2 + 180)), math.sin(math.radians(h2 + 180)))   # pointing back up
    return math.degrees(math.atan2(d[1], d[0]))

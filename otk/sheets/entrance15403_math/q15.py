"""ข้อ 15 — (x + c)² = (x − c)² + y² gives y² = 4cx.

``check`` tests the options with points of each curve."""
from math import hypot

PARAMS = {'s': 1}                               # the line x + sc = 0 and the point (sc, 0)
ANSWER = '1'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '1' if s == 1 else '2'


def check(s=1):
    ok = {'1', '2', '3', '4'}
    for c in (0.5, 2, -3):
        for t in (-4, -1, 2, 5):
            q = t * t / (4 * c)
            for i, (x, y) in enumerate(((q, t), (-q, t), (t, q), (t, -q)), 1):
                if abs(abs(x + s * c) - hypot(x - s * c, y)) > 1e-9:
                    ok.discard(str(i))
    return ', '.join(sorted(ok)) or '5'

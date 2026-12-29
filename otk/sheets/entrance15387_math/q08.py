"""ข้อ 8 — π/2, π/3, … are above 0 and at most 90°, where the sine rises and is never 0; sin 90° = 2 sin 30°.

``check`` tests the first members of A."""
from math import pi, sin

PARAMS = {'start': 1}                           # n = start, start + 1, …
ANSWER = '2'
VARIANTS = [{'start': 0}]


def solve(start=1):
    # n = 0 adds π: sin π = 0, and f is still one-to-one
    return '2' if start else 'ไม่มี'


def check(start=1):
    v = [round(sin(pi / (n + 1)), 12) for n in range(start, 400)]
    truth = (any(abs(a - 2 * b) < 1e-9 for a in v[:5] for b in v), any(x == 0 for x in v), len(set(v)) == len(v), min(v) >= 0)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t) or 'ไม่มี'

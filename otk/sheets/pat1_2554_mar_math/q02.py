"""ข้อ 2 — on (45°, 90°) 0 < cos x < sin x < 1, so (cos x)^(sin x) < (cos x)^(cos x) < (sin x)^(cos x) for every x: ก is right and ข, which says that
no such x exists, is wrong.

``ends`` are the ends in degrees. The answer is (ก, ข). ``check`` samples the interval."""
import math

PARAMS = {'ends': (45, 90)}
ANSWER = (True, False)
VARIANTS = [{'ends': (0, 45)}, {'ends': (30, 60)}, {'ends': (50, 80)}]


def solve(ends):
    # below 45° the sine is the smaller one and both inequalities turn round
    return ends[0] >= 45, ends[1] <= 45


def check(ends):
    a, b = ends
    xs = [math.radians(a + (b - a) * k / 500) for k in range(1, 500)]
    first = all(math.cos(x) ** math.sin(x) < math.sin(x) ** math.cos(x) for x in xs)
    return first, not any(math.cos(x) ** math.cos(x) < math.sin(x) ** math.cos(x) for x in xs if abs(x - math.pi / 4) > 1e-9)

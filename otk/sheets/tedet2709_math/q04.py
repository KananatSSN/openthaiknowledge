"""ข้อ 4 — The two corners of the 45° triangle and the two angles where the upright side cuts its slanting side.

``check`` measures the angles from the points; a is the size asked for."""
import cmath
import math

PARAMS = {'a': 45}
ANSWER = 4
VARIANTS = [{'a': 30}]


def solve(a=45):
    return [60, 90 - 60, 45, 90 - 45, 90 - 45, 45, 180 - 45 - 60, 30].count(a)


def check(a=45):
    p, right, low = 0, 1.62, -1.62j           # the 45-45-90 triangle
    s, t = 1.1, 1.1 - 1.1j * math.sqrt(3)     # the 30-60-90 triangle with p
    cut = 1.1 - 0.52j                         # upright side and slanting side
    mid = 1.62 / (1 + math.sqrt(3)) * (1 - 1j * math.sqrt(3))
    at = lambda x, u, v: round(abs(math.degrees(cmath.phase((u - x) / (v - x)))))
    marks = [at(p, s, t), at(p, t, low), at(right, p, low), at(cut, s, right), at(cut, t, low), at(low, p, right), at(mid, p, right), at(t, s, p)]
    return marks.count(a)


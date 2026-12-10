"""ข้อ 15 — the three resting faces have areas 240/2.5 = 96, 240/4 = 60 and 240/6 = 40; their product is (abc)², so abc = √230400 = 480.

The answer is the capacity. ``check`` recovers the edges 12, 8, 5 and multiplies."""

PARAMS = {'water': 240, 'levels': (2.5, 4.0, 6.0)}
ANSWER = 480
VARIANTS = [{'water': 120}, {'levels': (3.0, 4.0, 6.0)}, {'water': 360, 'levels': (2.0, 3.0, 4.0)}]
TOL = 1e-9


def solve(water=240, levels=(2.5, 4.0, 6.0)):
    import math
    p = 1.0
    for h in levels:
        p *= water / h
    v = math.sqrt(p)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(water=240, levels=(2.5, 4.0, 6.0)):
    import math
    A, B, C = (water / h for h in levels)     # ab, ac, bc
    a = math.sqrt(A * B / C)
    b, c = A / a, B / a
    v = a * b * c
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v

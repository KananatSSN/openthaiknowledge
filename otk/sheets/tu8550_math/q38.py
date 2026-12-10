"""ข้อ 38 — the base angles at the long base AB are 45° and 30°, so h(1 + √3) = 4√3 − 6, h = 9 − 5√3, and the area (2√3 + 3)(9 − 5√3)
= 3(√3 − 1).

The answer is the area. ``check`` builds the trapezoid in coordinates."""

PARAMS = {'ab': (4, 3), 'cd': 6, 'a': 45.0, 'c': 150.0}
ANSWER = 2.196152422706632
VARIANTS = [{'cd': 5}, {'a': 60.0}, {'ab': (8, 3), 'cd': 10}]
TOL = 1e-6
NOTE = '3(√3 − 1) ≈ 2.196.'


def solve(ab=(4, 3), cd=6, a=45.0, c=150.0):
    import math
    AB = ab[0] * math.sqrt(ab[1])
    b = 180 - c
    h = (AB - cd) / (1 / math.tan(math.radians(a)) + 1 / math.tan(math.radians(b)))
    return (AB + cd) / 2 * h


def check(ab=(4, 3), cd=6, a=45.0, c=150.0):
    import math
    AB = ab[0] * math.sqrt(ab[1])
    b = math.radians(180 - c)
    A, B = (0.0, 0.0), (AB, 0.0)
    lo, hi = 0.0, 100.0
    for _ in range(200):
        h = (lo + hi) / 2
        D = (h / math.tan(math.radians(a)), h)
        C = (AB - h / math.tan(b), h)
        if C[0] - D[0] > cd:
            lo = h
        else:
            hi = h
    P = [A, B, C, D]
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2

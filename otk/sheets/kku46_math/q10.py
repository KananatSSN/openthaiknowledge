"""ข้อ 10 — with t = √(3x): t² − t ≥ 2 gives t ≥ 2 and t² − t ≤ 6 gives t ≤ 3, so 3x is in [4, 9] and x in [4/3, 3].

The answer is the interval's ends (the file prints no choices). ``solve`` solves in t; ``check`` bisects the two crossings."""

PARAMS = {'k': 3, 'lo': 2, 'hi': 6}
ANSWER = (4 / 3, 3.0)
VARIANTS = [{'k': 2}, {'hi': 12}, {'k': 5, 'lo': 6, 'hi': 20}]
TOL = 1e-9


def solve(k=3, lo=2, hi=6):
    import math
    t1 = (1 + math.sqrt(1 + 4 * lo)) / 2
    t2 = (1 + math.sqrt(1 + 4 * hi)) / 2
    return t1 * t1 / k, t2 * t2 / k


def check(k=3, lo=2, hi=6):
    import math
    f = lambda x: k * x - math.sqrt(k * x)

    def cross(v):
        a, b = 1 / k, 1e6
        for _ in range(300):
            m = (a + b) / 2
            a, b = (m, b) if f(m) < v else (a, m)
        return a

    return cross(lo), cross(hi)

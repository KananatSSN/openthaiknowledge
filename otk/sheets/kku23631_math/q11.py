"""ข้อ 11 — with t = √(2x): t² − t ≥ 6 gives t ≥ 3 and t² − t ≤ 20 gives t ≤ 5, so 2x is in [9, 25] and x in [9/2, 25/2] (option 1).

The answer is the interval's ends. ``solve`` solves the quadratics in t; ``check`` bisects the left side's two crossings."""

PARAMS = {'lo': 6, 'hi': 20}
ANSWER = (4.5, 12.5)
VARIANTS = [{'lo': 2}, {'hi': 42}, {'lo': 12, 'hi': 30}]
TOL = 1e-9


def solve(lo=6, hi=20):
    import math
    t1 = (1 + math.sqrt(1 + 4 * lo)) / 2
    t2 = (1 + math.sqrt(1 + 4 * hi)) / 2
    return t1 * t1 / 2, t2 * t2 / 2


def check(lo=6, hi=20):
    import math
    f = lambda x: 2 * x - math.sqrt(2 * x)

    def cross(v):
        a, b = 0.25, 1e6                       # f increases for x > 1/8
        for _ in range(300):
            m = (a + b) / 2
            a, b = (m, b) if f(m) < v else (a, m)
        return a

    return cross(lo), cross(hi)

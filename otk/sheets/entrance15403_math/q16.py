"""ข้อ 16 — s = t⁴ + t² − t + 4, and at t = 3 it is 81 + 9 − 3 + 4 = 91. (Read as "during the third second" it would be 91 − 22 = 69, which is not listed.)

``check`` adds small steps."""
PARAMS = {'t': 3}
ANSWER = 91
VARIANTS = [{'t': 2}]
TOL = 1e-6


def solve(t=3):
    return t ** 4 + t * t - t + 4


def check(t=3):
    n = 6000
    h = t / n
    return 4 + sum(h * (4 * v ** 3 + 2 * v - 1) for v in ((k + 0.5) * h for k in range(n)))

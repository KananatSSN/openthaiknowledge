"""ข้อ 10 — f′ = 3(x + 3)(x − 1); on [−1, 2] compare f(−1) = 12, f(1) = −4, f(2) = 3: the maximum is 12.

f = x³ + bx² + cx + d on [lo, hi]. ``check`` takes the largest value on a fine grid."""
import math

PARAMS = {'b': 3, 'c': -9, 'd': 1, 'lo': -1, 'hi': 2}
ANSWER = 12
TOL = 1e-6
VARIANTS = [{'lo': -4, 'hi': 0}, {'lo': 0, 'hi': 2.5}, {'b': 0, 'c': -3, 'd': 0, 'lo': -2, 'hi': 2}]


def solve(b=3, c=-9, d=1, lo=-1, hi=2):
    f = lambda x: x ** 3 + b * x * x + c * x + d
    xs = [lo, hi]
    disc = 4 * b * b - 12 * c
    if disc >= 0:
        xs += [x for x in ((-2 * b + s * math.sqrt(disc)) / 6 for s in (1, -1)) if lo <= x <= hi]
    return max(f(x) for x in xs)


def check(b=3, c=-9, d=1, lo=-1, hi=2):
    n = 300000
    return max((lo + (hi - lo) * k / n) ** 3 + b * (lo + (hi - lo) * k / n) ** 2 + c * (lo + (hi - lo) * k / n) + d
               for k in range(n + 1))

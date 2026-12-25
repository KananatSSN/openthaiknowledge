"""ข้อ 28 — f(u) = 3u − 8, so 3g(x) − 8 = 3x − 14 and g(x) = x − 2. h(2x − 1) = 6x, h(t) = 3t + 3 and h′(0) = 3.

(f ∘ g)(x) = ``line``[0]·x + ``line``[1] and 6 is ``k``. ``check`` builds the functions from two values each."""
from fractions import Fraction

PARAMS = {'line': (3, -14), 'k': 6}
ANSWER = 3
VARIANTS = [{'k': 4}, {'line': (6, 1)}, {'line': (-9, 0), 'k': 5}]


def solve(line, k):
    return Fraction(k * line[0], 3) / 2


def check(line, k):
    def through(p, q):                                   # the line through two points
        m = Fraction(q[1] - p[1]) / (q[0] - p[0])
        return lambda t: p[1] + m * (t - p[0])
    f = through((Fraction(6, 3), -2), (Fraction(9, 3), 1))                       # x = 0 and x = 3
    f_inv = through((f(0), 0), (f(1), 1))
    g = lambda x: f_inv(line[0] * x + line[1])
    h = through((-1, k * g(0) + 12), (1, k * g(1) + 12))                         # t = 2x − 1
    step = Fraction(1, 1000)
    return (h(step) - h(-step)) / (2 * step)

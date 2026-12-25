"""ข้อ 6 — x ≥ 1 with (x − 1)/(x² − 4) ≥ 0 gives x = 1 or x > 2, so ก is wrong. g(x) = 0 at x = 1 and x² − 4 = 1: two values, ข is wrong.

The 4 is ``c``, and ``count`` the 1 of ข. The answer is (ก, ข) for D = (√c, ∞). ``check`` works on a grid of roots."""
import math

PARAMS = {'c': 4, 'count': 1}
ANSWER = (False, False)
VARIANTS = [{'count': 2}, {'c': 9, 'count': 2}, {'c': 9}]


def solve(c, count):
    # for c > 1 the point x = 1 is in the domain and x = √(c + 1) > √c is a second zero
    return c <= 1, count == 2


def check(c, count):
    f = lambda x: (x - 1) / (x * x - c)
    fits = lambda x: x * x != c and f(x) >= 0 and x >= 1
    xs = [k / 64 for k in range(0, 640)]
    domain = all(fits(x) == (x > math.sqrt(c)) for x in xs)
    zeros = int(fits(1) and f(1) == 0)
    g = lambda x: math.sqrt(f(x)) - math.sqrt(x - 1)
    inside = [x + 0.001 for x in xs if fits(x + 0.001) and x > 1]
    zeros += sum(g(a) * g(b) < 0 for a, b in zip(inside, inside[1:]))
    return domain, zeros == count

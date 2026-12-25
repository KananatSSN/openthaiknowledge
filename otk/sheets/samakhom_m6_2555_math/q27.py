"""ข้อ 27 — the number after ≤ is missing in print, so there is no answer; the key says โจทย์ไม่ครบ.

``bound`` stands for that number. With a bound, the answer is the least and greatest a (−½ and √2/4 for 1). ``solve`` looks at x = 0, x = 1 and
the vertex x = a; ``check`` uses a grid of x and bisection."""
import math
from fractions import Fraction

PARAMS = {'bound': None}
ANSWER = 'โจทย์ไม่ครบ'
TOL = 1e-4
VARIANTS = [{'bound': 1}, {'bound': 2}, {'bound': Fraction(7, 8)}]


def solve(bound):
    if bound is None:
        return 'โจทย์ไม่ครบ'
    r = math.sqrt(bound - Fraction(3, 4))
    low = max(-r, math.sqrt(max(Fraction(5, 4) - bound, 0)) - 1 if bound < Fraction(5, 4) else -r)
    return low, min(r, math.sqrt(bound + Fraction(5, 4)) - 1, r / math.sqrt(2))


def check(bound):
    if bound is None:
        return 'โจทย์ไม่ครบ'
    X = [k / 400 for k in range(401)]
    fits = lambda a: max(abs(x * x - 2 * a * x - a * a - 0.75) for x in X) <= bound

    def edge(far):
        lo, hi = 0.0, far
        for _ in range(40):
            a = (lo + hi) / 2
            lo, hi = (a, hi) if fits(a) else (lo, a)
        return lo
    return edge(-5.0), edge(5.0)

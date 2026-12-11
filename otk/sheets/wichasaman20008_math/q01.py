"""ข้อ 1 — square both sides: (3 − 2x)² − (3x − 7)² = (10 − 5x)(x − 4) ≥ 0, so 2 ≤ x ≤ 4 and a + b = 6.

|p + qx| ≥ |r + sx| (a bounded interval needs q² < s²). ``check`` bisects |p + qx| − |r + sx| for the interval's
ends."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': -2, 'r': -7, 's': 3}
ANSWER = 6
TOL = 1e-9
VARIANTS = [{'p': 1, 'q': 1, 'r': -5, 's': 2}, {'p': 0, 'q': 1, 'r': -6, 's': 3}, {'p': 5, 'q': 0, 'r': -1, 's': 2}]


def solve(p=3, q=-2, r=-7, s=3):
    if q * q >= s * s:
        return None
    # ((p − r) + (q − s)x)((p + r) + (q + s)x) ≥ 0, a downward parabola in x
    roots = [Fraction(-(p - r), q - s), Fraction(-(p + r), q + s)]
    return roots[0] + roots[1]


def check(p=3, q=-2, r=-7, s=3):
    h = lambda x: abs(p + q * x) - abs(r + s * x)
    xs = [k / 100 for k in range(-10000, 10001)]
    inside = [x for x in xs if h(x) >= 0]
    lo_in, hi_in = inside[0], inside[-1]
    assert all(h(x) >= 0 for x in xs if lo_in <= x <= hi_in)

    def edge(a, b):                         # a inside, b outside
        for _ in range(100):
            m = (a + b) / 2
            a, b = (m, b) if h(m) >= 0 else (a, m)
        return a
    return edge(lo_in, lo_in - 0.01) + edge(hi_in, hi_in + 0.01)

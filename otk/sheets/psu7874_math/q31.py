"""ข้อ 31 — |x + 4| − |2x − 1| rises to its peak 4.5 at x = ½ and falls on both sides, so exactly one solution needs a = 4.5, in [4, 5].

The answer is a. ``check`` counts solutions for a over a grid of quarters."""

from fractions import Fraction

PARAMS = {'p': (1, 4), 'q': (2, -1)}
ANSWER = 4.5
VARIANTS = [{'p': (1, 2)}, {'q': (4, -1)}, {'p': (1, 6), 'q': (2, 2)}]


def solve(p=(1, 4), q=(2, -1)):
    xs = [Fraction(-p[1], p[0]), Fraction(-q[1], q[0])]
    h = lambda x: abs(p[0] * x + p[1]) - abs(q[0] * x + q[1])
    return float(max(h(x) for x in xs))


def check(p=(1, 4), q=(2, -1)):
    b1, b2 = sorted((Fraction(-p[1], p[0]), Fraction(-q[1], q[0])))
    pieces = [(None, b1), (b1, b2), (b2, None)]
    good = []
    for k in range(-80, 81):
        a = Fraction(k, 4)
        sols, inf = set(), False
        for lo, hi in pieces:
            mid = (lo if lo is not None else hi - 1) if hi is None or lo is None else (lo + hi) / 2
            if lo is None:
                mid = hi - 1
            if hi is None:
                mid = lo + 1
            s1 = 1 if p[0] * mid + p[1] >= 0 else -1
            s2 = 1 if q[0] * mid + q[1] >= 0 else -1
            m = s1 * p[0] - s2 * q[0]
            c = s1 * p[1] - s2 * q[1]
            if m == 0:
                inf |= c == a
                continue
            x = (a - c) / m
            if (lo is None or x >= lo) and (hi is None or x <= hi):
                sols.add(x)
        if not inf and len(sols) == 1:
            good.append(float(a))
    return good[0] if len(good) == 1 else None

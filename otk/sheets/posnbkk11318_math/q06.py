"""ข้อ 6 — the coefficients (5, −16, a) give discriminants 256 − 20a (as is, or with 5 and a swapped), 25 + 64a (5 and −16 swapped) and
a² + 320 (−16 and a swapped); all three are squares only for a = 11 (36, 729, 441).

The answer is the tuple of all positive a for p x² + q x + a. ``check`` looks for a rational root of each swapped quadratic by the
rational root theorem."""

PARAMS = {'p': 5, 'q': -16}
ANSWER = (11,)
VARIANTS = [{'p': 3}, {'q': -10}, {'p': 2, 'q': -9}]
NOTE = 'Both roots are rational once one is, since the coefficients are integers.'


def solve(p=5, q=-16):
    import math
    sq = lambda v: v >= 0 and math.isqrt(v) ** 2 == v
    out = []
    for a in range(1, 10000):
        cs = (p, q, a)
        if all(sq(B * B - 4 * A * C) for A, B, C in ((cs[0], cs[1], cs[2]), (cs[1], cs[0], cs[2]), (cs[2], cs[1], cs[0]), (cs[0], cs[2], cs[1]))):
            out.append(a)
    return tuple(out)


def check(p=5, q=-16):
    from fractions import Fraction
    def divs(v):
        v = abs(v)
        return [d for d in range(1, v + 1) if v % d == 0]
    def rational_root(A, B, C):
        if C == 0:
            return True
        for u in divs(C):
            for w in divs(A):
                for sg in (1, -1):
                    r = Fraction(sg * u, w)
                    if A * r * r + B * r + C == 0:
                        return True
        return False
    out = []
    for a in range(1, 400):
        trios = [(p, q, a), (q, p, a), (a, q, p), (p, a, q)]
        if all(rational_root(*t) for t in trios):
            out.append(a)
    return tuple(out)

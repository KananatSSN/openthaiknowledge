"""ข้อ 29 — EBC is 5/8 of 64, and EMFN is half of EBC.

``check`` uses coordinates; s is the 64."""
from fractions import Fraction

PARAMS = {'s': 64}
ANSWER = 20
VARIANTS = [{'s': 48}]


def solve(s=64):
    return Fraction(5 * s, 16)


def check(s=64):
    def area(*p):
        return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1]))) / 2
    out = set()
    for e, f in ((1, 2), (2, 1), (3, 4)):
        h = Fraction(2 * s, 8)
        E, F = (Fraction(e), h), (Fraction(f), Fraction(0))
        M, N = (E[0] / 2, h / 2), ((E[0] + 5) / 2, h / 2)
        out.add(area(E, M, F, N))
    return out.pop() if len(out) == 1 else None


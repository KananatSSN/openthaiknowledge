"""ข้อ 25 — p(x) = (x² − 1)(ax² + 4x + 2); three different roots need x = 1 again, a = −6, so S = {1, −1, −1/3}.

``check`` starts from the possible third root and a repeated one."""
from fractions import Fraction

PARAMS = {'p0': -2, 'd0': -4}
ANSWER = Fraction(-1, 3)
VARIANTS = [{'d0': 4}, {'p0': 3, 'd0': 6}, {'p0': 5, 'd0': -10}]


def solve(p0=-2, d0=-4):
    b, c = -d0, -p0
    found = set()
    for a in (-b - c, b - c, Fraction(b * b, 4 * c)):          # root 1, root −1, or a double root
        if a == 0:
            continue
        if a == -b - c:
            roots = {1, Fraction(c, a)}
        elif a == b - c:
            roots = {-1, Fraction(-c, a)}
        else:
            roots = {Fraction(-b) / (2 * a)}
        S = roots | {1, -1}
        if len(S) == 3:
            found.add(sum(S))
    total, = found
    return total


def check(p0=-2, d0=-4):
    k = Fraction(d0, -p0)                        # 1/r + 1/s = −b/c for the roots r, s of the quadratic
    thirds = {1 / (k - s) for s in (1, -1) if k != s} | ({2 / k} if k else set())
    r, = thirds - {1, -1}
    return r                                     # 1 and −1 cancel

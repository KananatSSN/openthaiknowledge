"""ข้อ 3 — The three corner triangles are congruent, so DEF is equilateral. The answer is the option number.

``check`` measures with coordinates; order lists the statements."""
from cmath import rect
from math import pi

PARAMS = {'order': ('ADF', 'CEF', 'BED', 'DEF', 'same')}
ANSWER = 4
VARIANTS = [{'order': ('ADF', 'DEF', 'BED', 'CEF', 'same')}]


def solve(order=('ADF', 'CEF', 'BED', 'DEF', 'same')):
    return order.index('DEF') + 1


def check(order=('ADF', 'CEF', 'BED', 'DEF', 'same')):
    A, B, C = rect(1, pi / 2), rect(1, 7 * pi / 6), rect(1, -pi / 6)
    F, D, E = A + 0.3 * (C - A), B + 0.3 * (A - B), C + 0.3 * (B - C)

    def sides(*p):
        return sorted(round(abs(p[i] - p[i - 1]), 9) for i in range(3))

    def equal(*p):
        s = sides(*p)
        return s[0] == s[2]
    true = {'ADF': equal(A, D, F), 'CEF': equal(C, E, F), 'BED': equal(B, E, D), 'DEF': equal(D, E, F), 'same': sides(A, D, F) == sides(D, E, F)}
    ok = [true[s] for s in order]
    return ok.index(True) + 1 if ok.count(True) == 1 else None


"""ข้อ 20–22 — รูปของ y_p สำหรับ y″ − 4y′ + 4y = xⁿe^{rx} (r อาจเป็นเชิงซ้อนสำหรับ e^{ax}cos bx).

2 is a double root: ข้อ 20 (r = 2, n = 0) needs y_p = Ax²e^{2x}, i.e. powers (2, 2).
The answer is (lowest, highest) power of x. ``check`` fits trial forms (shared ``yp_powers``).
"""

from otk.sheets._shared.calculus import yp_powers

PARAMS = {"p": -4.0, "q": 4.0, "r": 2.0, "n": 0}
ANSWER = (2, 2)
VARIANTS = [{"r": -2.0}, {"n": 1}, {"r": complex(-2, 1), "n": 1}]


def solve(p=-4.0, q=4.0, r=2.0, n=0):
    r = complex(r)
    s = 0
    if abs(r * r + p * r + q) < 1e-12:
        s = 2 if abs(2 * r + p) < 1e-12 else 1
    return (s, s + n)


def check(p=-4.0, q=4.0, r=2.0, n=0):
    return yp_powers(p, q, r, n)

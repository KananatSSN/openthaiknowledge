"""ข้อ 3 — lim_{x→0.5} f(x) = L (L = 2): (A) lim_{x→0.5⁻} f = f(0.5)? (B) lim_{x→0.5⁺} f = lim_{x→0.5} f?

B follows from the existence of the two-sided limit; A needs f(0.5) = L, which nothing gives. The answer is
(A always true, B always true) = (False, True): option 4. ``check`` tries functions with the right limit
and every value at 0.5 and tests both statements numerically.
"""

PARAMS = {"L": 2.0}
ANSWER = (False, True)
VARIANTS = [{"L": 0.0}, {"L": -1.0}, {"L": 5.0}]


def solve(L=2.0):
    value_at_point_is_given = False
    return (value_at_point_is_given, True)


def check(L=2.0):
    a_all, b_all = True, True
    for value in (L, L + 1.0, L - 3.0):
        def f(x, value=value):
            return value if x == 0.5 else L + (x - 0.5) * 3

        left = f(0.5 - 1e-9)
        right = f(0.5 + 1e-9)
        a_all &= abs(left - f(0.5)) < 1e-6
        b_all &= abs(right - L) < 1e-6
    return (a_all, b_all)

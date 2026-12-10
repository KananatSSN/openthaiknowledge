"""ข้อ 6.1 — α = (1 2)(3 4 5), β = (3 4 6)(7 8) in S₈, right to left: (βα)²⁵⁶²(αβ)²⁰¹⁹ = (1 2)(3 5)(4 6)(7 8).

The answer is the image tuple of 1…8. ``solve`` multiplies tuples and reduces exponents mod the orders; ``check`` traces points
(``_perm``) and multiplies powers out.
"""

from otk.sheets.ssru72745_math._grp import compose

from ._perm import by_tracing, by_tuples, power

A = ((1, 2), (3, 4, 5))
B = ((3, 4, 6), (7, 8))
PARAMS = {"e1": 2562, "e2": 2019}
ANSWER = (2, 1, 5, 6, 3, 4, 8, 7)
VARIANTS = [{"e1": 1, "e2": 1}, {"e1": 2563}, {"e2": 2020}]
NOTE = ("The paper does not say which way products compose; the course's printed keys compose right to left, which gives "
        "(1 2)(3 5)(4 6)(7 8) (left to right gives (1 2)(3 6)(4 5)(7 8)). The transcriber left it blank.")


def solve(e1=2562, e2=2019):
    ba, ab = by_tuples(8, B + A), by_tuples(8, A + B)
    return tuple(v + 1 for v in compose(power(ba, e1), power(ab, e2)))


def check(e1=2562, e2=2019):
    ba, ab = by_tracing(8, B + A), by_tracing(8, A + B)
    x = tuple(range(8))
    for _ in range(e1 % 12):
        x = compose(x, ba)
    y = tuple(range(8))
    for _ in range(e2 % 12):
        y = compose(y, ab)
    return tuple(v + 1 for v in compose(x, y))

"""ข้อ 11 — ชนิดของ (a x + b y + c) dx + (d x + e) dy = 0 (a = 2, b = 1, c = 0, d = 1, e = −4).

b = d makes it exact; dy/dx = −(ax + by + c)/(dx + e) is linear in y; e ≠ 0 rules out
homogeneous; b ≠ 0 rules out separable. So more than one listed type holds: (exact, linear).
``solve`` uses the shared closed classifier, ``check`` the numeric one.
"""

from otk.sheets._shared.odes import classify, classify_numeric

from ._eqs import P

PARAMS = {"a": 2.0, "b": 1.0, "c": 0.0, "d": 1.0, "e": -4.0}
ANSWER = ("exact", "linear")
VARIANTS = [{"d": 2.0}, {"e": 0.0}, {"b": 0.0, "d": 0.0, "c": 1.0}]


def _eq(a, b, c, d, e):
    return P((a, 1, 0), (b, 0, 1), (c, 0, 0)), P((d, 1, 0), (e, 0, 0))


def solve(a=2.0, b=1.0, c=0.0, d=1.0, e=-4.0):
    return classify(*_eq(a, b, c, d, e))


def check(a=2.0, b=1.0, c=0.0, d=1.0, e=-4.0):
    return classify_numeric(*_eq(a, b, c, d, e))

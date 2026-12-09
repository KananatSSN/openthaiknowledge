"""ข้อ 9 — นิยามความต่อเนื่องที่ x = a: f is continuous at a when (1) f(a) is defined, (2) lim_{x→a} f(x) exists, and
(3) lim_{x→a} f(x) = f(a).

A definition, with no printed answer; the item records the three conditions, applied to ข้อ 10's function (all hold
for m = 2) (``_cont``).
"""

from ._cont import conditions, conditions_numeric

PARAMS = {"m": 2.0}
ANSWER = (("f(a) defined", True), ("lim exists", True), ("lim = f(a)", True))
VARIANTS = [{"m": 3.0}, {"m": 1.0}, {"m": -2.0}]
NOTE = "A definition, with no printed answer; recorded as its three conditions, checked on item 10's function."


def solve(m=2.0):
    return conditions(m)


def check(m=2.0):
    return conditions_numeric(m)

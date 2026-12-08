"""ข้อ 2 — รูปที่ 1: f บน x ≥ 0 โดย f ≤ 0 (here f = −c xᵖ); รูปที่ 2: สมมาตรรอบแกน y และอยู่เหนือแกน x.

Option 1 |f(x)| lives on x ≥ 0 only; option 2 f(|x|) is even but ≤ 0; option 3 −f(|x|) is even and ≥ 0;
option 4 f(−x) lives on x ≤ 0 only. The answer is the tuple of matching options: (3,). ``solve`` reasons
from how each option uses x and the sign; ``check`` samples the functions.
"""

import math

PARAMS = {"c": 1.0, "p": 0.5}
ANSWER = (3,)
VARIANTS = [{"c": 2.0}, {"p": 2.0}, {"c": 0.5, "p": 1.0}]
# (argument: "x", "|x|" or "-x"; outer sign; absolute value outside)
OPTIONS = {1: ("x", 1, True), 2: ("|x|", 1, False), 3: ("|x|", -1, False), 4: ("-x", 1, False)}


def solve(c=1.0, p=0.5):
    out = []
    for o, (arg, sign, outer_abs) in OPTIONS.items():
        both_sides = arg == "|x|"
        nonnegative = outer_abs or sign < 0  # f ≤ 0, so −f ≥ 0
        if both_sides and nonnegative:
            out.append(o)
    return tuple(out)


def check(c=1.0, p=0.5):
    def f(x):
        if x < 0:
            raise ValueError
        return -c * x ** p

    def g(o, x):
        arg, sign, outer_abs = OPTIONS[o]
        v = f(x if arg == "x" else abs(x) if arg == "|x|" else -x)
        return abs(v) if outer_abs else sign * v

    out = []
    for o in OPTIONS:
        try:
            vals = [(g(o, x), g(o, -x)) for x in (0.3, 1.1, 2.5)]
        except ValueError:
            continue
        if all(abs(a - b) < 1e-12 and a >= 0 for a, b in vals) and math.isclose(g(o, 0.0), 0.0, abs_tol=1e-12):
            out.append(o)
    return tuple(out)

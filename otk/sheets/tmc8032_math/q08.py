"""ข้อ 8 — cos 2θ = −3/5 and sin 2θ = −4/5; clockwise the point is (−3/5, 4/5).

``check`` turns the point (1, 0) twice by whole-number steps; turns is the number of arcs θ."""
from math import atan2, cos, sin

PARAMS = {'turns': 2}
ANSWER = (-3 / 5, 4 / 5)
VARIANTS = [{'turns': 4}]


def solve(turns=2):
    z = complex(-1, 2)
    w = (z ** turns).conjugate() / 5 ** (turns / 2)
    return w.real, w.imag


def check(turns=2):
    t = atan2(2, -1)
    return cos(-turns * t), sin(-turns * t)

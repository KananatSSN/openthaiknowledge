"""ข้อ 33 — ค่าสูงสุดสัมพัทธ์ −1/4 ที่ x = 0. ข้อ 32's scan, reporting the maxima."""

from . import q32

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = ((0.0, -0.25),)
VARIANTS = [{"p": 3.0}, {"q": 1.0}, {"p": -2.0, "q": 3.0}]
TOL = q32.TOL


def solve(p=1.0, q=2.0):
    return q32.solve(p, q)[1]


def check(p=1.0, q=2.0):
    return q32.check(p, q)[1]

"""ข้อ 6 — ค่าต่ำสุดสัมพัทธ์ของ x³ + y³ − 3xy: −1 at (1, 1). ข้อ 5's classification, reporting the minima."""

from . import q05

PARAMS = {"a": 1.0}
ANSWER = (-1.0,)
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = q05.TOL


def solve(a=1.0):
    return q05.solve(a)[1]


def check(a=1.0):
    return q05.check(a)[1]

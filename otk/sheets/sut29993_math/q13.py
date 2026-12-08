"""ข้อ 13 — รูปใดแสดงว่า f หาอนุพันธ์ที่ a ได้: รูปที่ 1 และ 3. ข้อ 12's graphs."""

from ._figs import differentiable, differentiable_numeric

PARAMS = {"a": 0.0, "s": 1.0}
ANSWER = (1, 3)
VARIANTS = [{"a": 1.0}, {"s": 0.5}, {"a": -2.0, "s": 2.0}]


def solve(a=0.0, s=1.0):
    return tuple(k for k, ok in differentiable(a, s).items() if ok)


def check(a=0.0, s=1.0):
    return tuple(k for k, ok in differentiable_numeric(a, s).items() if ok)

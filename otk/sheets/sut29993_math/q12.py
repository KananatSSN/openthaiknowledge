"""ข้อ 12 — รูปใดแสดงว่า f หาอนุพันธ์ที่ a ไม่ได้: รูปที่ 2 (cusp), 4 (corner), 5 (jump). The answer is (2, 4, 5).

``solve`` compares the hand-worked one-sided slopes; ``check`` takes one-sided difference quotients.
"""

from ._figs import differentiable, differentiable_numeric

PARAMS = {"a": 0.0, "s": 1.0}
ANSWER = (2, 4, 5)
VARIANTS = [{"a": 1.0}, {"s": 0.5}, {"a": -2.0, "s": 2.0}]


def solve(a=0.0, s=1.0):
    return tuple(k for k, ok in differentiable(a, s).items() if not ok)


def check(a=0.0, s=1.0):
    return tuple(k for k, ok in differentiable_numeric(a, s).items() if not ok)

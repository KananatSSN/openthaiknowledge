"""ข้อ 13 — The logarithm needs (x − 1)² < 100, so −9 < x < 11; the root is at most 10, so 0 < y ≤ 5.

``check`` tests the ends and the values."""
from math import log10, sqrt

PARAMS = {'plus': 0}                            # 100 − (x − 1)², or the same + plus
ANSWER = '5'
VARIANTS = [{'plus': 21}]


def solve(plus=0):
    return '5' if plus == 0 else 'ไม่มี'


def check(plus=0):
    def f(x):
        q = 100 - (x - 1) ** 2 + plus
        return 5 ** log10(sqrt(q)) if q > 0 else None
    D = (f(-9) is not None, f(11) is not None)
    if f(-9 - 1e-9) is not None or f(11 + 1e-9) is not None:
        return 'ไม่มี'
    v = [f(-9 + k / 100) for k in range(1, 2000)] + [f(-9 + 1e-13)]
    R = (min(v) <= 0, abs(max(v) - 5) < 1e-9)   # is 0 reached, is 5 reached
    O_ = (((True, True), (True, True)), ((False, True), (True, True)), ((True, False), (True, False)),
          ((True, False), (False, False)), ((False, False), (False, True)))
    return ', '.join(str(i) for i, o in enumerate(O_, 1) if o == (D, R)) or 'ไม่มี'

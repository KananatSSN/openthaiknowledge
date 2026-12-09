"""ข้อ 4 — f(2x + 1) = 1 − x², so f(u) = 1 − ((u − 1)/2)² and f′(u) = −(u − 1)/2: f′(3) = −1.

The answer is the value. ``check`` differences f (built from the definition by u = 2x + 1) numerically (buu73217 ``_num``).
"""


from otk.sheets.buu73217_math._num import deriv

PARAMS = {"u": 3.0}
ANSWER = -1.0
VARIANTS = [{"u": 1.0}, {"u": -2.0}, {"u": 7.0}]
TOL = 1e-7


def solve(u=3.0):
    return -(u - 1) / 2


def check(u=3.0):
    def f(v):
        x = (v - 1) / 2                 # 2x + 1 = v
        return 1 - x * x

    return deriv(f, u)

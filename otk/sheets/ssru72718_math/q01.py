"""ข้อ 1 — lim_{x→0}(x² + kx)/x = k (k = 1).

The answer is the limit. ``check`` evaluates the expression next to the point (buu73217 ``_num.near``).
"""


from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 1.0}
ANSWER = 1.0
VARIANTS = [{"k": 2.0}, {"k": -3.0}, {"k": 0.5}]
TOL = 1e-6


def solve(k=1.0):
    return k


def check(k=1.0):
    return near(lambda x: (x * x + k * x) / x, 0.0)

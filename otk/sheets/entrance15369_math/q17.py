"""ข้อ 17 — with t = 3^(1/4): 3 + 3t³ = t³(t + 3) and the lower part is (t + 2)(t + 3), so log₃ of t³/(t + 2).

``check`` evaluates the fraction and the options."""
from math import log, sqrt

PARAMS = {'c': 6}
ANSWER = '1'
VARIANTS = [{'c': 5}]


def _pick(v):
    def lg(x):
        return log(x) / log(3)
    options = (0.75 - lg(3 ** 0.25 + 2), 0.25 - lg(3 ** 0.5 + 2), 0.75 - lg(19) / 4, 0.25 - lg(19) / 4)
    return ', '.join(str(i) for i, o in enumerate(options, 1) if abs(o - v) < 1e-9) or 'ไม่มี'


def solve(c=6):
    t = 3 ** 0.25
    # t² + 5t + c has the factor t + 3 only for c = 6
    return _pick(3 / 4 - log(t + 2) / log(3)) if c == 6 else 'ไม่มี'


def check(c=6):
    return _pick(log((3 + 3 * sqrt(sqrt(27))) / (sqrt(3) + 5 * sqrt(sqrt(3)) + c)) / log(3))

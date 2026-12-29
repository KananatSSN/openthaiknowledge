"""ข้อ 44 — The sum gains 6.5: 7.965. Σx² = 6866 − 25.49 + 3.14 = 6843.65, so s = √(68.4365 − 63.4412) = 2.235.

``check`` builds 100 data with the wrong pair and mends them."""
from math import sqrt

PARAMS = {'right': (1.7, 0.5)}
ANSWER = '2'
VARIANTS = [{'right': (0.7, -15)}]
_O = ((7.965, 1.2453), (7.965, 2.2350), (7.865, 1.6818), (7.865, 2.5645))


def _pick(m, s):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o[0] - m) < 5e-4 and abs(o[1] - s) < 1e-4) or '5'


def solve(right=(1.7, 0.5)):
    m = (790 - 0.7 + 5 + sum(right)) / 100
    q = 100 * (2.5 ** 2 + 7.9 ** 2) - 0.7 ** 2 - 25 + sum(v * v for v in right)
    return _pick(m, sqrt(q / 100 - m * m))


def check(right=(1.7, 0.5)):
    s, q = 790 + 4.3, 100 * (2.5 ** 2 + 7.9 ** 2) - 0.49 - 25       # the other 98: two values, 49 of each
    c = s / 98
    d = sqrt(q / 98 - c * c)
    x = [c - d] * 49 + [c + d] * 49
    w = x + [0.7, -5]
    if abs(sum(w) / 100 - 7.9) > 1e-9 or abs(sum((v - 7.9) ** 2 for v in w) / 100 - 6.25) > 1e-9:
        return None
    x += right
    m = sum(x) / 100
    return _pick(m, sqrt(sum((v - m) ** 2 for v in x) / 100))

"""ข้อ 3 — 154.08 cm. The answer is the option number.

``check`` turns each height back into a bone length."""
from fractions import Fraction

PARAMS = {'o': [15408, 20532, 13848, 17200, 18180]}
ANSWER = 1
VARIANTS = [{'o': [20532, 13848, 17200, 18180, 15408]}]


def solve(o=[15408, 20532, 13848, 17200, 18180]):
    return o.index(293 * 40 + 3688) + 1


def check(o=[15408, 20532, 13848, 17200, 18180]):
    return next(k for k, h in enumerate(o, 1) if Fraction(h - 3688, 293) == 40)


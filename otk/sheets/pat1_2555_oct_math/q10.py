"""ข้อ 10 — tan of the right side is (¼ − 4/3)/(1 + 1/3) = −13/16, and cot(π/2 + t) = −tan t = 13/16, choice 4.

The item is ill-posed: the right side is about −0.682 and arcsec takes no negative value, so no x exists. The key's 13/16 comes from
using the right side itself as the angle, as here. The numbers are 17 = ``m`` and 5 = ``n`` (arccos 2/√5). ``check`` measures the
angles."""
import math
from fractions import Fraction

PARAMS = {'m': 17, 'n': 5}
ANSWER = Fraction(13, 16)
VARIANTS = [{'m': 2}, {'n': 13}, {'m': 10, 'n': 20}]


def solve(m, n):
    u, v = 1 / math.sqrt(m - 1), math.sqrt(n - 4) / 2     # the two tangents
    w = 2 * v / (1 - v * v)
    return -(u - w) / (1 + u * w)


def check(m, n):
    t = math.asin(1 / math.sqrt(m)) - 2 * math.acos(2 / math.sqrt(n))
    return math.cos(math.pi / 2 + t) / math.sin(math.pi / 2 + t)

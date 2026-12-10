"""ข้อ 32 — r = 7, h = 24 give slant 25, so πr(r + l) = (22/7)·7·32 = 704 (option 4).

The answer is the total area for radius r and height h. ``check`` adds the unrolled sector and the base."""

from fractions import Fraction

PARAMS = {'r': 7, 'h': 24, 'pi': '22/7'}
ANSWER = 704
VARIANTS = [{'h': 24, 'r': 10}, {'r': 14, 'h': 48}, {'r': 21, 'h': 20}]
TOL = 1e-9
NOTE = 'The paper gives no π here; the key uses 22/7.'


def solve(r=7, h=24, pi='22/7'):
    import math
    v = float(Fraction(pi)) * r * (r + math.hypot(r, h))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(r=7, h=24, pi='22/7'):
    import math
    sl = math.sqrt(r * r + h * h)
    sector = (2 * math.pi * r / sl) / 2 * sl * sl
    v = (sector + math.pi * r * r) * float(Fraction(pi)) / math.pi
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v

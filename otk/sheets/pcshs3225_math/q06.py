"""ข้อ 1.6 — speeds are in the ratio 800 : 960 : 1000, so when Kaew has 1000 m Keng has 1200 and Klin 1250: 50 m apart.

The answer is the gap. ``check`` runs the riders second by second at those speeds."""

from fractions import Fraction

PARAMS = {'d': (800, 960, 1000), 'at': 1000}
ANSWER = 50
VARIANTS = [{'at': 1200}, {'d': (800, 900, 1000)}, {'d': (600, 900, 960), 'at': 800}]


def solve(d=(800, 960, 1000), at=1000):
    v = Fraction(abs(d[2] - d[1]) * at, d[0])
    return int(v) if v.denominator == 1 else float(v)


def check(d=(800, 960, 1000), at=1000):
    t = Fraction(at, d[0])                 # in units of the time Kaew takes for d[0]
    pos = [x * t for x in d]
    v = abs(pos[2] - pos[1])
    return int(v) if v.denominator == 1 else float(v)

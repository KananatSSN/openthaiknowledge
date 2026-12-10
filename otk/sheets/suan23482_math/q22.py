"""ข้อ 22 — the cube is 30 cm a side; 22,000 cm³ left stand 22000/900 = 24 4/9 cm deep.

The answer is the depth. ``check`` searches the side."""

from fractions import Fraction

PARAMS = {'vol': 27000, 'out': 5000}
ANSWER = 220 / 9
VARIANTS = [{'out': 9000}, {'vol': 64000}, {'vol': 8000, 'out': 2000}]
TOL = 1e-12


def solve(vol=27000, out=5000):
    s = round(vol ** (1 / 3))
    assert s ** 3 == vol
    return float(Fraction(vol - out, s * s))


def check(vol=27000, out=5000):
    s = next(k for k in range(1, 1000) if k ** 3 == vol)
    return (vol - out) / (s * s)

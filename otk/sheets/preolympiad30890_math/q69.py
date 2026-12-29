"""ข้อ 69 — x = 180 − 35 − 86 = 59; the triangles are similar, so y = 6·12/9 = 8 and x − 4y = 27.

``check`` uses exterior angles and the ratio NC : NF."""
from fractions import Fraction

PARAMS = {'fo': 6, 'fn': 9, 'nc': 12, 'n': 35, 'c': 86}
ANSWER = 27
VARIANTS = [{'nc': 6}, {'n': 40, 'c': 80}, {'fo': 5, 'fn': 10, 'nc': 8}]


def solve(fo=6, fn=9, nc=12, n=35, c=86):
    return 180 - n - c - 4 * Fraction(fo * nc, fn)


def check(fo=6, fn=9, nc=12, n=35, c=86):
    outside = n + c                              # exterior angle at I
    y = next(y for y in (Fraction(i, 60) for i in range(1, 6000)) if y * fn == nc * fo)
    return 180 - outside - (y + y + y + y)

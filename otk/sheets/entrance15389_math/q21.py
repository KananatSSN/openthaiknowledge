"""ข้อ 21 — y = 2ˣ + 2⁻ˣ, so 2ˣ is the greater root of t² − yt + 1 = 0.

``check`` works y out and puts it in the options."""
from math import log2, log10, sqrt

PARAMS = {'c': 2}
ANSWER = '1'
VARIANTS = [{'c': -2}]


def solve(c=2):
    return '1' if c > 0 else '2'                # y = 2ˣ − 2⁻ˣ gives t² − yt − 1 = 0


def check(c=2):
    left = {1, 2, 3, 4}
    for x in (0.3, 1, 2.5):
        y = sqrt(4 ** x + 4 ** -x + c)
        vals = [f((y + sqrt(max(0, y * y + s))) / 2) for f, s in ((log2, -4), (log2, 4), (log10, -4), (log10, 4))]
        left &= {i for i, v in enumerate(vals, 1) if abs(v - x) < 1e-9}
    return ', '.join(map(str, sorted(left)))

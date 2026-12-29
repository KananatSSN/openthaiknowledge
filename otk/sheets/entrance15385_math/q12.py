"""ข้อ 12 — (x² + 3x − 30)/2 = x gives x = 5 or −6.

``check`` tests whole numbers in the printed equation."""
from math import log

PARAMS = {'c': 30}
ANSWER = '4'
VARIANTS = [{'c': 6}]
_O = ((-11, 0), (0, 8), (-10, 5), (-7, 7))


def solve(c=30):
    r = (1 + 4 * c) ** 0.5
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a < (-1 - r) / 2 and (r - 1) / 2 < b)


def check(c=30):
    s = [x for x in range(-20, 21) if abs((x * x + 3 * x - c) * log(3) / log(9) - x) < 1e-9]
    assert len(s) == 2
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if all(a < x < b for x in s))

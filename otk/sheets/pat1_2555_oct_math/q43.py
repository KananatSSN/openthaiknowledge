"""ข้อ 43 — y = x² and y = 1 + 2z. x + x² + (x² − 1)/2 = 16 gives 3x² + 2x − 33 = 0, x = 3, y = 9, z = 4: 108.

16 is ``s``. ``check`` tries the triples in the printed equations."""
from math import isqrt

PARAMS = {'s': 16}
ANSWER = 108
VARIANTS = [{'s': 42}, {'s': 80}, {'s': 130}]


def solve(s):
    r = isqrt(4 + 12 * (2 * s + 1))
    x = (r - 2) // 6
    assert 3 * x * x + 2 * x == 2 * s + 1
    return x ** 3 * (x * x - 1) // 2


def check(s):
    out = [x * y * z for x in range(1, s) for y in range(1, s - x) for z in (s - x - y,)
           if 3 ** y == 3 * 9 ** z and y ** (x + z) == x ** (2 * (x + z))]
    return out[0] if len(out) == 1 else None

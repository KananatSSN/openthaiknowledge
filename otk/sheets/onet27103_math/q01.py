"""ข้อ 1 — The root is |xz|y², so |xz| = −xz and xz < 0; xz > 0 cannot be, the signs of xy and yz are free.

``sign`` is the sign on the right side. The answer lists the impossible options. ``check`` tries signs."""
from itertools import product

NAMES = ('xz < 0', 'xz > 0', 'xy > 0', 'yz < 0', 'yz > 0')
PARAMS = {'sign': -1}
ANSWER = 'xz > 0'
VARIANTS = [{'sign': 1}]


def solve(sign=-1):
    # |xz| = sign · xz settles only the sign of xz
    return 'xz > 0' if sign < 0 else 'xz < 0'


def check(sign=-1):
    seen = set()
    for x, y, z in product((-3, -2, 2, 5), repeat=3):
        if abs((x**2 * y**4 * z**2) ** 0.5 - sign * x * y**2 * z) < 1e-9:
            seen |= {n for n, t in zip(NAMES, (x * z < 0, x * z > 0, x * y > 0, y * z < 0, y * z > 0)) if t}
    return ', '.join(n for n in NAMES if n not in seen)

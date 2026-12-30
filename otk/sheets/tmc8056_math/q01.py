"""ข้อ 1 — (x + (y + z))(x − (y + z)) = x² − (y + z)².

``check`` compares the options at many whole numbers; s is the sign of z in the second factor."""
from itertools import product

PARAMS = {'s': -1}
ANSWER = 'x² − (y + z)²'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    # with (x + y + z)(x − y + z) the square is taken of x + z, which is none of the options
    return 'x² − (y + z)²' if s < 0 else 'ไม่มี'


def check(s=-1):
    options = {'x² − y² − z²': lambda x, y, z: x * x - y * y - z * z, 'x² − y² + z²': lambda x, y, z: x * x - y * y + z * z,
               'x² − xy − xz − z²': lambda x, y, z: x * x - x * y - x * z - z * z, 'x² − (y + z)²': lambda x, y, z: x * x - (y + z) ** 2,
               'x² − (y − z)²': lambda x, y, z: x * x - (y - z) ** 2}
    pts = list(product(range(-3, 4), repeat=3))
    return ', '.join(k for k, f in options.items() if all((x + y + z) * (x - y + s * z) == f(x, y, z) for x, y, z in pts)) or 'ไม่มี'

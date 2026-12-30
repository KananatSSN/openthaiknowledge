"""ข้อ 5 — (1 + a)/√(2(2 + a²)) = 1/2 needs 1 + a > 0; squaring gives a = 0 or −4, and only a = 0 has the angle 60°.

The key prints {−4, 0}, but a = −4 gives 120°, so no option is right. ``check`` measures the angles over a net of values;
deg is the angle."""
from math import acos, degrees, sqrt

PARAMS = {'deg': 60}
ANSWER = '{0}'
VARIANTS = [{'deg': 120}]


def solve(deg=60):
    # 4(1 + a)² = 2(2 + a²): a = 0 or a = −4, sorted by the sign of 1 + a
    return '{' + ', '.join(str(a) for a in (-4, 0) if (1 + a > 0) == (deg < 90)) + '}'


def check(deg=60):
    found = []
    for k in range(-4000, 4001):
        a = k / 100
        if abs(degrees(acos((1 + a) / sqrt(2 * (2 + a * a)))) - deg) < 1e-9:
            found.append(f'{a:g}')
    return '{' + ', '.join(found) + '}'

"""ข้อ 29 — ab > 0 picks z = cos 30° + i sin 30° from the cube roots of i. iz⁵ is at 90° + 150° = 240°, so
|iz⁵ + 2|² = 1 + 4 + 4 cos 240° = 3.

5 is ``n`` and 2 is ``add``. ``check`` finds the cube roots by Newton's method."""
import math

PARAMS = {'n': 5, 'add': 2}
ANSWER = 3
VARIANTS = [{'n': 4}, {'n': 7, 'add': 3}, {'n': 2, 'add': 1}]


def solve(n, add):
    return 1 + add * add + 2 * add * math.cos(math.radians(90 + 30 * n))


def check(n, add):
    found = []
    for start in (1 + 1j, -1 + 1j, -1j, 1 - 1j, -1 - 1j):
        z = start
        for _ in range(200):
            z -= (z ** 3 - 1j) / (3 * z * z)
        if abs(z ** 3 - 1j) < 1e-12 and z.real * z.imag > 1e-6 and all(abs(z - w) > 1e-6 for w in found):
            found.append(z)
    assert len(found) == 1
    return abs(1j * found[0] ** n + add) ** 2

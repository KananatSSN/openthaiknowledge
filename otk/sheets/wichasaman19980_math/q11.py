"""ข้อ 11 — The roots are 90° apart from 20°; z₂ is at 290°, z₃ at 110°, z₄ at 200°, so z₄³ = 8 cis 600° = −4 − 4√3i.

The answer is (real part, imaginary part). ``check`` picks the roots by their stated signs."""
import cmath
import math

PARAMS = {'r': 2, 'deg': 20}
ANSWER = (-4, -4 * math.sqrt(3))
VARIANTS = [{'deg': 10}, {'r': 3}, {'r': 1, 'deg': 75}]


def solve(r=2, deg=20):
    t = math.radians(3 * (deg + 180))
    return (r ** 3 * math.cos(t), r ** 3 * math.sin(t))


def check(r=2, deg=20):
    z1 = cmath.rect(r, math.radians(deg))
    rest = [z1 * 1j, -z1, -1j * z1]
    found = [(z2, z3) for z2 in rest for z3 in rest if z2 != z3 and z2.real > 0 and z3.imag > 0]
    assert len(found) == 1
    z4 = next(z for z in rest if z not in found[0])
    return ((z4 ** 3).real, (z4 ** 3).imag)

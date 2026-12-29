"""ข้อ 28 — Complex numbers have no order, so 5 is wrong. 4 is wrong as well: for z = −1 − i, tan 45° = 1 but |z|(cos 45° + i sin 45°) = 1 + i. (The key has 5.)

``check`` tests numbers, with θ = tan⁻¹(b/a) in 4."""
from math import atan, atan2, cos, sin

PARAMS = {'angle': 'any'}                       # θ in 4 is any angle with this tangent, or the angle of z
ANSWER = '4, 5'
VARIANTS = [{'angle': 'of z'}]


def solve(angle='any'):
    return '4, 5' if angle == 'any' else '5'


def check(angle='any'):
    Z = [complex(a, b) for a in (-2, -1, 1, 3) for b in (-2, 1, 2)]
    four = True
    for z in Z:
        t = atan(z.imag / z.real) if angle == 'any' else atan2(z.imag, z.real)
        four = four and abs(z - abs(z) * complex(cos(t), sin(t))) < 1e-9
    try:
        five = all(abs(z) >= z for z in Z)
    except TypeError:
        five = False
    t = (all(abs(z * z.conjugate() - abs(z) ** 2) < 1e-9 for z in Z), all(z.imag + w.imag == (z + w).imag for z in Z for w in Z),
         all(abs(z) == abs(z.conjugate()) for z in Z), four, five)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)

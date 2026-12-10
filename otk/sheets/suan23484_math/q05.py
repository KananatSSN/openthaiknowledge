"""ข้อ 5 — rabbits 5/13, foxes 3/13, cheetahs 2.5/13 and sheep 2/13 leave 0.5/13 for the 17 lions: 442 animals, so rabbits and sheep
are 170 + 68 = 238.

The answer is rabbits plus sheep. ``check`` tries zoo sizes."""

from fractions import Fraction

PARAMS = {'r': (5, 13), 'f': (3, 5), 'c': (5, 6), 's': (1, 4), 'lions': 17}
ANSWER = 238
VARIANTS = [{'lions': 34}, {'lions': 51}, {'lions': 68}]


def solve(r=(5, 13), f=(3, 5), c=(5, 6), s=(1, 4), lions=17):
    R = Fraction(*r)
    Fx = R * Fraction(*f)
    C = Fx * Fraction(*c)
    Sh = (R + Fx) * Fraction(*s)
    T = lions / (1 - R - Fx - C - Sh)
    v = T * (R + Sh)
    return int(v) if v.denominator == 1 else float(v)


def check(r=(5, 13), f=(3, 5), c=(5, 6), s=(1, 4), lions=17):
    for T in range(1, 10 ** 5):
        R = Fraction(T * r[0], r[1])
        Fx = R * f[0] / f[1]
        C = Fx * c[0] / c[1]
        Sh = (R + Fx) * s[0] / s[1]
        if T - R - Fx - C - Sh == lions and all(x.denominator == 1 for x in (R, Fx, C, Sh)):
            return int(R + Sh)
    return None

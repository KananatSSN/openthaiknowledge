"""ข้อ 26 — z = −½ ± i√3/2 = cos 120° + i sin 120° and −cos 60° − i sin 60°: choice 4.

``b`` is the coefficient of z. The answer lists the equal sets. ``check`` puts the numbers into the equation."""
import cmath
import math

PARAMS = {'b': 1}
ANSWER = (4,)
VARIANTS = [{'b': -1}, {'b': 2}, {'b': 0}]
C, S = (lambda d: math.cos(math.radians(d))), (lambda d: math.sin(math.radians(d)))
SETS = ((complex(-C(120), -S(60)), complex(C(60), S(60))), (complex(C(120), S(60)), complex(-C(60), S(60))),
        (complex(-C(120), -S(120)), complex(-C(60), S(60))), (complex(C(120), S(120)), complex(-C(60), -S(60))))


def solve(b):
    d = cmath.sqrt(b * b - 4)
    tidy = lambda zs: {(round(z.real, 9) + 0.0, round(z.imag, 9) + 0.0) for z in zs}
    return tuple(i for i, s in enumerate(SETS, 1) if tidy(s) == tidy(((-b + d) / 2, (-b - d) / 2)))


def check(b):
    count = 1 if b * b == 4 else 2
    return tuple(i for i, (z, w) in enumerate(SETS, 1)
                 if all(abs(v * v + b * v + 1) < 1e-9 for v in (z, w)) and (1 if abs(z - w) < 1e-9 else 2) == count)

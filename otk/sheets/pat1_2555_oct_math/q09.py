"""ข้อ 9 — cos 75°/cos 15° = tan 15° = 2 − √3: choice 1. Choice 2 gives cos 10° + cos 50° = √3 cos 20°; 3 has the fraction upside down;
4 is the formula
for sin 2A − sin 2B, not + cos 2B.

``deg`` is the 75 with 15 its complement and ``shift`` replaces the 40 of choice 2. The answer lists the true ones. ``check`` uses
random angles."""
import math

PARAMS = {'deg': 75, 'shift': 40}
ANSWER = (1,)
VARIANTS = [{'shift': 20}, {'deg': 60}, {'deg': 45, 'shift': -10}]


def solve(deg, shift):
    r = math.radians
    return tuple(i for i, ok in enumerate((abs(math.tan(r(90 - deg)) - 2 + math.sqrt(3)) < 1e-12,
                                           abs(math.sin(r(shift)) - math.cos(r(20)) + math.cos(r(10))) < 1e-12,
                                           False, False), 1) if ok)


def check(deg, shift):
    c, s, t = (lambda x: math.cos(math.radians(x))), (lambda x: math.sin(math.radians(x))), (lambda x: math.tan(math.radians(x)))
    near = lambda u, v: abs(u - v) < 1e-9
    angles = (13, 37, 52, 101, 200)
    rows = (near(c(deg), (2 - math.sqrt(3)) * c(90 - deg)), near(c(10) + s(shift), c(20)),
            all(near(t(3 * A) * t(A), (c(2 * A) + c(4 * A)) / (c(2 * A) - c(4 * A))) for A in angles),
            all(near(s(2 * A) + c(2 * B), 2 * s(A - B) * c(A + B)) for A in angles for B in angles))
    return tuple(i for i, ok in enumerate(rows, 1) if ok)

"""ข้อ 21 — z⁴ = cis 120°, so the roots are at 30°, 120°, 210°, 300°; cis 30° − cis(300° − 330°) = 2i sin 30° = i.

``check`` finds the roots by iteration and sorts them by quadrant; s is the sign of √3 i."""
PARAMS = {'s': 1}
ANSWER = (0, 1)
VARIANTS = [{'s': -1}]


def solve(s=1):
    from math import cos, pi, sin
    first = pi / 6 if s > 0 else pi / 3               # argument of z₁; the others follow at right angles
    t = first + 3 * pi / 2 - (2 * first + 3 * pi / 2)
    return round(cos(first) - cos(t), 12), round(sin(first) - sin(t), 12)


def check(s=1):
    c = complex(-1, s * 3 ** 0.5) / 2
    r = [complex(0.4, 0.9) ** k for k in range(4)]
    for _ in range(200):
        for i in range(4):
            rest = 1
            for j in range(4):
                if j != i:
                    rest *= r[i] - r[j]
            r[i] -= (r[i] ** 4 - c) / rest
    q = {(z.real > 0, z.imag > 0): z for z in r}
    z1, z2, z3, z4 = q[True, True], q[False, True], q[False, False], q[True, False]
    w = z1 - z4 / (z2 * z3)
    return round(w.real, 9) + 0.0, round(w.imag, 9) + 0.0

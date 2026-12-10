"""ข้อ 26 — 12x² + 7xy − 12y² + 48x − 36y = (4x − 3y)(3x + 4y + 12): two lines with slopes 4/3 and −3/4, perpendicular (option 4).

The answer is the option: 3 parallel lines, 4 perpendicular lines, 0 otherwise. ``solve`` factors over the integers; ``check``
classifies the conic by its determinant and A + C."""

PARAMS = {'co': (12, 7, -12, 48, -36, 0)}
ANSWER = 4
VARIANTS = [{'co': (1, 0, -1, 0, 0, 0)}, {'co': (1, 2, 1, 3, 3, 2)}, {'co': (1, 0, 1, 0, 0, -1)}]
NOTE = 'Variants are a perpendicular pair, a parallel pair and a circle (0).'


def solve(co=(12, 7, -12, 48, -36, 0)):
    A, B, C, D, E, Fc = co
    for p in range(-12, 13):
        for q in range(-12, 13):
            for r in range(-24, 25):
                if p == 0 and q == 0:
                    continue
                # (p x + q y + r)(s x + t y + u)
                for s in range(-12, 13):
                    if p * s != A:
                        continue
                    for t in range(-12, 13):
                        if p * t + q * s != B or q * t != C:
                            continue
                        for u in range(-24, 25):
                            if p * u + r * s == D and q * u + r * t == E and r * u == Fc:
                                if p * s + q * t == 0:
                                    return 4
                                if p * t - q * s == 0:
                                    return 3
                                return 0
    return 0


def check(co=(12, 7, -12, 48, -36, 0)):
    import numpy as np
    A, B, C, D, E, Fc = co
    M = np.array([[A, B / 2, D / 2], [B / 2, C, E / 2], [D / 2, E / 2, Fc]], float)
    det = np.linalg.det(M)
    disc = B * B - 4 * A * C
    if abs(det) > 1e-9:
        return 0
    if disc > 0:
        return 4 if A + C == 0 else 0
    if disc == 0:
        return 3
    return 0

"""ข้อ 37 — the tangent side CD is n long and AB is a chord of the same length; BC = m ± √(m² − (n/2)²) is rational only if
m² − (n/2)² is a square. Among the choices only m = 40 works (n = 48 or 64); m = 80 with n = 96 also fits but is not offered.

The answer is the offered m that works. ``check`` evaluates BC and tests it for a small denominator."""

from fractions import Fraction

PARAMS = {'opts': (24, 32, 40, 48, 56), 'step': 8}
ANSWER = 40
VARIANTS = [{'opts': (24, 32, 48, 56, 80)}, {'opts': (16, 40, 64)}, {'step': 4, 'opts': (20, 24, 28)}]
NOTE = 'AB is read as a chord that is not a diameter (n < 2m), as the transcript does.'


def solve(opts=(24, 32, 40, 48, 56), step=8):
    import math
    out = []
    for m in opts:
        ok = False
        for n in range(10, 100):
            if n % step == 0 and n % 2 == 0 and n // 2 < m:
                d2 = m * m - (n // 2) ** 2
                if math.isqrt(d2) ** 2 == d2:
                    ok = True
        if ok:
            out.append(m)
    return out[0] if len(out) == 1 else tuple(out)


def check(opts=(24, 32, 40, 48, 56), step=8):
    import math
    out = []
    for m in opts:
        for n in range(step, 100, step):
            if n >= 10 and n / 2 < m:
                bc = m + math.sqrt(m * m - n * n / 4)
                if abs(Fraction(bc).limit_denominator(1000) - Fraction(bc)) < 1e-9:
                    out.append(m)
                    break
    return out[0] if len(out) == 1 else tuple(out)

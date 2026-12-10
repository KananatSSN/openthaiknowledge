"""ข้อ 24 — in the time of 66 kangaroo jumps the frog makes 154 and the rabbit 110; with head starts of 44 and 30 of their own jumps
they meet, so 66K = 198F = 140R: R : K = 66/140 = 33 : 70 (option 3).

The answer is the true option. The head starts are counted in each animal's own jumps. ``check`` solves the jump lengths with numpy."""

from fractions import Fraction

PARAMS = {'rates': (7, 5, 3), 'lead': (44, 30), 'k_jumps': 66}
ANSWER = 3
VARIANTS = [{'lead': (44, 40)}, {'k_jumps': 33}, {'rates': (6, 5, 3)}]


def solve(rates=(7, 5, 3), lead=(44, 30), k_jumps=66):
    t = Fraction(k_jumps, rates[2])
    f = Fraction(k_jumps, lead[0] + rates[0] * t)
    r = Fraction(k_jumps, lead[1] + rates[1] * t)            # jump lengths with the kangaroo's = 1
    sts = [f == Fraction(3, 7), f / r == Fraction(7, 9), r == Fraction(33, 70), (f, r) == (Fraction(3, 9), Fraction(5, 9))]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(rates=(7, 5, 3), lead=(44, 30), k_jumps=66):
    import numpy as np
    t = k_jumps / rates[2]
    # unknown jump lengths f, r with kangaroo = 1: (lead + rate·t)·len = k_jumps
    M = np.diag([lead[0] + rates[0] * t, lead[1] + rates[1] * t])
    f, r = np.linalg.solve(M, [k_jumps, k_jumps])
    close = lambda a, b: abs(a - b) < 1e-9
    sts = [close(f, 3 / 7), close(f / r, 7 / 9), close(r, 33 / 70), close(f, 1 / 3) and close(r, 5 / 9)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)

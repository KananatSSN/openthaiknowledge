"""ข้อ 1 — 8x⁶ − 7x³ − 1 = (8x³ + 1)(x³ − 1) = (2x + 1)(4x² − 2x + 1)(x − 1)(x² + x + 1), so 4x² − 2x + 1 is a factor.

``check`` divides the polynomial by each option; middle is the coefficient of x³."""
from fractions import Fraction

PARAMS = {'middle': -7}
ANSWER = (1,)
VARIANTS = [{'middle': 0}]
OPTIONS = {1: (4, -2, 1), 2: (1, -1, 1), 3: (2, -4, 1), 4: (2, -1), 5: (1, 1, -1)}


def solve(middle=-7):
    # factors of the options: evaluate at a root of each option with exact arithmetic on pairs a + b·t, t² = −p·t − q
    good = []
    for k, opt in OPTIONS.items():
        lead = Fraction(opt[0])
        if len(opt) == 2:
            t = -opt[1] / lead
            zero = 8 * t ** 6 + middle * t ** 3 - 1 == 0
        else:
            p, q = opt[1] / lead, opt[2] / lead
            powers = [(Fraction(1), Fraction(0))]
            for _ in range(6):
                a, b = powers[-1]
                powers.append((-q * b, a - p * b))
            zero = all(8 * powers[6][i] + middle * powers[3][i] - powers[0][i] == 0 for i in (0, 1))
        if zero:
            good.append(k)
    return tuple(good)


def check(middle=-7):
    good = []
    for k, opt in OPTIONS.items():
        rest = [Fraction(c) for c in (8, 0, 0, middle, 0, 0, -1)]
        while len(rest) >= len(opt):
            m = rest[0] / opt[0]
            rest = [r - m * (opt[i] if i < len(opt) else 0) for i, r in enumerate(rest)][1:]
        if not any(rest):
            good.append(k)
    return tuple(good)


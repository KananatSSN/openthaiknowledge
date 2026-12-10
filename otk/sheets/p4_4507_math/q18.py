"""ข้อ 18 — 96.508 = 90 + 6 + 0.5 + 0.008 (option 2).

The answer is the tuple of nonzero place values, largest first. ``solve`` walks the digit string; ``check`` peels places off the exact value."""

from fractions import Fraction

PARAMS = {'num': '96.508'}
ANSWER = (90, 6, 0.5, 0.008)
VARIANTS = [{'num': '96.58'}, {'num': '305.27'}, {'num': '7.046'}]


def solve(num='96.508'):
    whole, frac = num.split(".")
    out = [int(d) * 10 ** (len(whole) - 1 - i) for i, d in enumerate(whole) if d != "0"]
    out += [float(Fraction(int(d), 10 ** (i + 1))) for i, d in enumerate(frac) if d != "0"]
    return tuple(out)


def check(num='96.508'):
    v = Fraction(num)
    out = []
    place = Fraction(10) ** 4
    while v > 0:
        d = v // place
        if d:
            out.append(int(d * place) if place >= 1 else float(d * place))
            v -= d * place
        place /= 10
    return tuple(out)

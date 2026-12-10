"""ข้อ 20 — guessing 3 litres for 2.8 litres is 0.2 litre = 200 ml out (option 1).

The answer is the error in millilitres. ``check`` works in millilitres from the start."""

PARAMS = {'guess': 3, 'real': 2.8}
ANSWER = 200
VARIANTS = [{'real': 2.65}, {'guess': 4}, {'guess': 1.5, 'real': 1.75}]


def solve(guess=3, real=2.8):
    from fractions import Fraction
    v = abs(Fraction(str(guess)) - Fraction(str(real))) * 1000
    return int(v) if v.denominator == 1 else float(v)


def check(guess=3, real=2.8):
    return abs(round(guess * 1000) - round(real * 1000))

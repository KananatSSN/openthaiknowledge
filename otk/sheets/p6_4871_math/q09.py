"""ข้อ 9 — the wire is 2(13 + 15) = 56 cm, so each side of the square is 56 ÷ 4 = 14 cm (option 1).

The answer is the square's side. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` tries sides."""

from fractions import Fraction

PARAMS = {'w': 13, 'ln': 15}
ANSWER = 14
VARIANTS = [{'w': 9}, {'ln': 21}, {'w': 5, 'ln': 6}]


def solve(w=13, ln=15):
    v = Fraction(2 * (w + ln), 4)
    return int(v) if v.denominator == 1 else float(v)


def check(w=13, ln=15):
    for s in range(1, 100000):
        if 4 * s == 2 * (w + ln):
            return s
    return (w + ln) / 2

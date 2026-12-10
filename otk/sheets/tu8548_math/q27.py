"""ข้อ 27 — (S − 4)(h + 5) = Sh and (S + 12)(h − 3) = Sh give 5S − 4h = 20 and −3S + 12h = 36: S = 8 (h = 5).

The answer is the original base area. ``check`` tries whole bases and heights."""

from fractions import Fraction

PARAMS = {'d1': (4, 5), 'd2': (12, 3)}
ANSWER = 8
VARIANTS = [{'d1': (3, 3)}, {'d2': (2, 1)}, {'d1': (3, 4), 'd2': (6, 2)}]


def solve(d1=(4, 5), d2=(12, 3)):
    (a, b), (c, d) = d1, d2
    # b S - a h = a b ; -d S + c h = c d
    det = Fraction(b * c - a * d)
    v = (a * b * c + a * c * d) / det
    return int(v) if v.denominator == 1 else float(v)


def check(d1=(4, 5), d2=(12, 3)):
    (a, b), (c, d) = d1, d2
    for S in range(1, 1000):
        for h in range(1, 1000):
            if (S - a) * (h + b) == S * h and (S + c) * (h - d) == S * h:
                return S
    return None

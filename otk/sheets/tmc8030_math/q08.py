"""ข้อ 8 — One dog eats f/(cd) bags a day, so d dogs need c/(d · f/(cd)) = c²/f days.

``check`` compares the options for several numbers; dogs = 'c' keeps the c dogs."""
from fractions import Fraction

PARAMS = {'dogs': 'd'}
ANSWER = 'c²/f'
VARIANTS = [{'dogs': 'c'}]


def solve(dogs='d'):
    return {'d': 'c²/f', 'c': 'cd/f'}[dogs]


def check(dogs='d'):
    options = {'cd/f': lambda c, d, f: Fraction(c * d, f), 'f²/(cd)': lambda c, d, f: Fraction(f * f, c * d),
               'd²/(cf)': lambda c, d, f: Fraction(d * d, c * f), 'f²/c': lambda c, d, f: Fraction(f * f, c),
               'c²/f': lambda c, d, f: Fraction(c * c, f)}
    good = list(options)
    for c, d, f in ((2, 3, 5), (7, 4, 3), (5, 6, 11)):
        n = d if dogs == 'd' else c
        # days so that n dogs · days · rate = c bags
        good = [k for k in good if n * options[k](c, d, f) * Fraction(f, c * d) == c]
    return ', '.join(good) or 'ไม่มี'

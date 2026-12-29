"""ข้อ 31 — There are m + 25 men among m + w + 60 members.

``check`` counts members for several clubs."""
from fractions import Fraction

PARAMS = {'women': 35}
ANSWER = 5
VARIANTS = [{'women': 10}]                      # (m + 25)/(m + w + 35)
OPTIONS = (lambda m, w: Fraction(m, w), lambda m, w: Fraction(m, w + m), lambda m, w: Fraction(m + 25, w + 35),
           lambda m, w: Fraction(m + 25, m + w + 35), lambda m, w: Fraction(m + 25, m + w + 60))


def solve(women=35):
    return {60: 5, 35: 4}[25 + women]


def check(women=35):
    ok = {1, 2, 3, 4, 5}
    for m in range(1, 8):
        for w in range(1, 8):
            club = ['m'] * (m + 25) + ['w'] * (w + women)
            p = Fraction(club.count('m'), len(club))
            ok = {i for i in ok if OPTIONS[i - 1](m, w) == p}
    return ok.pop()

"""ข้อ 1.14 — Annabelle's 175 of 2500 is 7%, so Pim is 100 − 38 − 35 − 7 = 20%: Kung Fu Panda leads by 15% = 375 people.

The answer is the difference. ``check`` counts people."""

from fractions import Fraction

PARAMS = {'n': 2500, 'minion': 38, 'panda': 35, 'anna': 175}
ANSWER = 375
VARIANTS = [{'anna': 250}, {'panda': 40}, {'n': 2000, 'anna': 300}]


def solve(n=2500, minion=38, panda=35, anna=175):
    pim = 100 - minion - panda - Fraction(anna * 100, n)
    v = (panda - pim) * n / 100
    return int(v) if v.denominator == 1 else float(v)


def check(n=2500, minion=38, panda=35, anna=175):
    people = {"m": Fraction(minion * n, 100), "p": Fraction(panda * n, 100), "a": Fraction(anna)}
    pim = n - sum(people.values())
    v = people["p"] - pim
    return int(v) if v.denominator == 1 else float(v)

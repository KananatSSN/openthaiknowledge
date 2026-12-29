"""ข้อ 5 — 80 bags of 250 g are 20 kg, leaving 25.5 − 20 = 5.5 kg.

``check`` takes the bags out one at a time in grams."""
from fractions import Fraction

PARAMS = {'stock': Fraction(51, 2), 'bags': 80, 'grams': 250}
ANSWER = Fraction(11, 2)
VARIANTS = [{'bags': 60}, {'grams': 200}, {'stock': Fraction(121, 4), 'bags': 40, 'grams': 500}]


def solve(stock=Fraction(51, 2), bags=80, grams=250):
    return stock - Fraction(bags * grams, 1000)


def check(stock=Fraction(51, 2), bags=80, grams=250):
    left = stock * 1000
    for _ in range(bags):
        left -= grams
    return left / 1000

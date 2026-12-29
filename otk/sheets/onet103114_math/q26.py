"""ข้อ 26 — แอน and จิ๋ว have 375 − 195 = 180 together, so จิ๋ว has (180 − 25)/2 = 77.5.

``check`` tries half marks."""
from fractions import Fraction

PARAMS = {'three': 65, 'five': 75, 'more': 25}
ANSWER = 77.5
VARIANTS = [{'more': 10}, {'three': 60}, {'five': 70, 'more': 15}]


def solve(three=65, five=75, more=25):
    return Fraction(5 * five - 3 * three - more, 2)


def check(three=65, five=75, more=25):
    for k in range(400):
        jew = Fraction(k, 2)
        if (3 * three + jew + jew + more) / 5 == five:
            return jew

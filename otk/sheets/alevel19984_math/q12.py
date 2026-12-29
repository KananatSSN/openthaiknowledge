"""ข้อ 12 — After n years there is 1,000(1.01ⁿ + 1.01ⁿ⁻¹) = 2,010·1.01ⁿ⁻¹ > 4,020, so n − 1 > 69.6 and n = 71.

``check`` runs the account year by year."""
import math
from fractions import Fraction

PARAMS = {'deposit': 1000, 'target': 4020}
ANSWER = 71
VARIANTS = [{'target': 3015}, {'target': 6030}, {'deposit': 1500}]


def solve(deposit=1000, target=4020):
    return math.floor(math.log(target / (2.01 * deposit)) / math.log(1.01)) + 2


def check(deposit=1000, target=4020):
    money, year = Fraction(0), 0
    while money <= target:
        year += 1
        if year <= 2:
            money += deposit
        money *= Fraction(101, 100)
    return year

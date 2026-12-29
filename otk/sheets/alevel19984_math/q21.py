"""ข้อ 21 — Each page is clean with probability 0.8, so all 20 are clean with (0.8)²⁰.

``check`` takes the chance of at least one bad page away from 1."""
from fractions import Fraction
from math import comb

PARAMS = {'pages': 20, 'bad': 0.2}
ANSWER = 0.8 ** 20
VARIANTS = [{'pages': 10}, {'bad': 0.1}, {'pages': 6, 'bad': 0.5}]


def solve(pages=20, bad=0.2):
    return (1 - bad) ** pages


def check(pages=20, bad=0.2):
    b = Fraction(str(bad))
    return 1 - sum(comb(pages, k) * b ** k * (1 - b) ** (pages - k) for k in range(1, pages + 1))

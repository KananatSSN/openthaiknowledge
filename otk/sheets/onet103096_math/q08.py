"""ข้อ 8 — a = 25 · 200 = 5,000 and b = 30 · 160 = 4,800, so a = b + 200.

The answer is a − b. ``check`` adds up the shirts."""
from fractions import Fraction

PARAMS = {'price': 200, 'em': 25, 'beam': 30, 'off': 20}
ANSWER = 200
VARIANTS = [{'em': 24}, {'off': 10}, {'price': 150, 'beam': 40}]


def solve(price=200, em=25, beam=30, off=20):
    def pay(n):
        return Fraction(n * price * (100 - off if n >= 30 else 100), 100)
    return pay(em) - pay(beam)


def check(price=200, em=25, beam=30, off=20):
    cut = price - Fraction(price * off, 100)
    return sum(price if em < 30 else cut for _ in range(em)) - sum(price if beam < 30 else cut for _ in range(beam))

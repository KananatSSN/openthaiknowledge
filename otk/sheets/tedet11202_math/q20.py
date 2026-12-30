"""ข้อ 20 — AB = 25 and BC = 30.

``check`` checks the triangle with Pythagoras; h is DE, s the area and p the perimeter."""
from fractions import Fraction

PARAMS = {'h': 12, 's': 300, 'p': 80}
ANSWER = 20
VARIANTS = [{'h': 24, 's': 1200, 'p': 160}]


def solve(h=12, s=300, p=80):
    ab = Fraction(s, h)
    bc = p - 2 * ab
    return 2 * s / bc


def check(h=12, s=300, p=80):
    for ad in range(1, 200):
        for bd in range(1, 200):
            if ad * bd == s:
                ab = (ad * ad + bd * bd) ** 0.5
                if abs(2 * ab + 2 * bd - p) < 1e-9 and abs(ad * bd / ab - h) < 1e-9:
                    return ad


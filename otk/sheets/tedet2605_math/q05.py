"""ข้อ 5 — 10√2 + 7 − 10√2 + 16 = 23.

``check`` computes with high precision; c is the 8."""
from decimal import Decimal

PARAMS = {'c': 8}
ANSWER = 23
VARIANTS = [{'c': 9}]


def solve(c=8):
    return 7 + 2 * c


def check(c=8):
    return round(float(Decimal(200).sqrt() + 7 - 2 * (Decimal(50).sqrt() - c)), 9)


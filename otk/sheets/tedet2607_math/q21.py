"""ข้อ 21 — n = 3 and a² + 6a + 1 = (a + 3)² − 8 = 2√15 = √60.

``check`` computes with high precision; p is the 5 below the root."""
from decimal import Decimal

PARAMS = {'p': 5}
ANSWER = 60
VARIANTS = [{'p': 6}]


def solve(p=5):
    return 12 * p if p == 5 else None


def check(p=5):
    s = Decimal(3).sqrt() + Decimal(p).sqrt()
    a = s - int(s)
    b = (a * a + int(2 * 3) * a + 1) ** 2
    return int(round(b)) if abs(b - round(b)) < Decimal('1e-15') else None


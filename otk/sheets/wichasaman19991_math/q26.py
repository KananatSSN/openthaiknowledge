"""ข้อ 26 — Fourth powers give m < 2·25 = 50, so the largest natural number is 49.

The inequality is m^(1/4) < b^(1/4)·√r. ``check`` compares the two sides to 40 digits."""
from decimal import Decimal, localcontext

PARAMS = {'b': 2, 'r': 5}
ANSWER = 49
VARIANTS = [{'b': 3}, {'r': 7}, {'b': 5, 'r': 3}]


def solve(b=2, r=5):
    return b * r * r - 1


def check(b=2, r=5):
    with localcontext() as ctx:
        ctx.prec = 40
        side = Decimal(b).sqrt().sqrt() * Decimal(r).sqrt()
        m = 1
        while side - Decimal(m + 1).sqrt().sqrt() > Decimal('1e-30'):
            m += 1
    return m

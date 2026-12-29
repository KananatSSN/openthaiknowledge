"""ข้อ 8 — 3√5 < 4√3 < 5√2, so the expression is (5√2 − 4√3) − (5√2 − 3√5) + (4√3 − 3√5) = 0.

``nums`` are the squares 48, 50, 45 under one root. ``check`` computes with decimals."""
from decimal import Decimal, getcontext

PARAMS = {'x': 48, 'y': 50, 'z': 45}
ANSWER = 0
TOL = 1e-9
VARIANTS = [{'x': 32, 'y': 2, 'z': 8}, {'x': 2, 'y': 50, 'z': 18}]


def solve(x=48, y=50, z=45):
    # |a − b| − |c − b| + |a − c| is 0 when a lies between c and b, and twice a gap otherwise
    a, b, c = (v ** 0.5 for v in (x, y, z))
    if min(b, c) <= a <= max(b, c):
        return 0
    return (2 * (min(abs(a - b), abs(a - c)) if min(a, b) <= c <= max(a, b) else abs(a - b))) ** 2


def check(x=48, y=50, z=45):
    getcontext().prec = 40
    a, b, c = (Decimal(v).sqrt() for v in (x, y, z))
    return round(float((abs(a - b) - abs(c - b) + abs(a - c)) ** 2), 9)

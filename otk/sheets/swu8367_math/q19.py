"""ชุดเสริม ข้อ 8 — durian is a quarter of 300 = 75 kg, longkong 120 and sapodilla 105; trays of ห.ร.ม. 15 kg give 8 + 5 + 7 = 20 trays.

The answer is the trays. ``check`` tries the fruit weights and tray sizes."""

from fractions import Fraction

PARAMS = {'total': 300, 'k': 3, 'less': 15}
ANSWER = 20
VARIANTS = [{'total': 400, 'less': 20}, {'less': 45}, {'total': 240, 'less': 12}]


def solve(total=300, k=3, less=15):
    import math
    d = Fraction(total, k + 1)
    lk = (total - d + less) / 2
    sp = lk - less
    vals = [int(v) for v in (lk, d, sp)]
    g = math.gcd(*vals)
    return sum(v // g for v in vals)


def check(total=300, k=3, less=15):
    for d in range(1, total):
        for lk in range(1, total):
            sp = lk - less
            if sp > 0 and lk + d + sp == total and lk + sp == k * d:
                g = max(t for t in range(1, min(lk, d, sp) + 1) if lk % t == 0 and d % t == 0 and sp % t == 0)
                return (lk + d + sp) // g
    return None

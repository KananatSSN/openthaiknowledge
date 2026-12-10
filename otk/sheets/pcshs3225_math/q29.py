"""ข้อ 3.2.3 — Kawin's 98 baht is 1 + 77/7 = 12 km; Pipo charges 35 + 60 = 95 for 12 km.

The answer is Pipo's fare. ``check`` bisects Kawin's fare then adds Pipo's kilometre by kilometre."""

from fractions import Fraction

PARAMS = {'paid': 98}
ANSWER = 95
VARIANTS = [{'paid': 77}, {'paid': 126}, {'paid': 56}]


def solve(paid=98):
    def pipo(d):
        if d <= 2:
            return Fraction(35)
        if d <= 12:
            return 35 + 6 * (d - 2)
        return 35 + 60 + 4 * (d - 12)
    kawin = lambda d: 21 + 7 * (d - 1) if d >= 1 else Fraction(21)
    d = 1 + Fraction(paid - 21, 7)
    assert kawin(d) == paid
    v = pipo(d)
    return int(v) if v.denominator == 1 else float(v)


def check(paid=98):
    def pipo(d):
        if d <= 2:
            return Fraction(35)
        if d <= 12:
            return 35 + 6 * (d - 2)
        return 35 + 60 + 4 * (d - 12)
    kawin = lambda d: 21 + 7 * (d - 1) if d >= 1 else Fraction(21)
    def inv(f, money):
        lo, hi = 1.0, 1000.0
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) < money else (lo, m)
        return round(hi, 6)
    d = round(inv(lambda x: float(kawin(Fraction(x))), paid))
    return 35 + sum(6 if 2 < k <= 12 else 4 for k in range(3, d + 1))

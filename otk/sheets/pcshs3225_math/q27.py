"""ข้อ 3.2.1 — Pipo's fare is 95 at 12 km and 4 a km after, so 105 baht buys 14.5 km; Kawin's 21 + 7(d − 1) = 105 gives 13 km.

The answer is (Pipo's km, Kawin's km). ``check`` bisects each fare."""

from fractions import Fraction

PARAMS = {'money': 105}
ANSWER = (14.5, 13.0)
VARIANTS = [{'money': 99}, {'money': 119}, {'money': 133}]
TOL = 1e-6


def solve(money=105):
    def pipo(d):
        if d <= 2:
            return Fraction(35)
        if d <= 12:
            return 35 + 6 * (d - 2)
        return 35 + 60 + 4 * (d - 12)
    kawin = lambda d: 21 + 7 * (d - 1) if d >= 1 else Fraction(21)
    m = Fraction(money)
    dp = 2 + (m - 35) / 6 if m <= 95 else 12 + (m - 95) / 4
    dk = 1 + (m - 21) / 7
    assert pipo(dp) == m and kawin(dk) == m
    return (float(dp), float(dk))


def check(money=105):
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
    return (inv(lambda d: float(pipo(Fraction(d))), money), inv(lambda d: float(kawin(Fraction(d))), money))

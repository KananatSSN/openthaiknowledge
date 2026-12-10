"""ข้อ 5 — from ♣/2 = ◊/3, ◊/5 = ♡/8, ♡/3 = 2♠ and ♠/8 = ■/7: ◊ = 3♣/2, ♡ = 12♣/5, ♠ = 2♣/5, ■ = 7♣/20, so ♣ : ■ = 20 : 7.

The answer is (♣, ■) in lowest terms. Each link (p, q) says p·(left) = q·(right). ``check`` tries whole values of ♣."""

from fractions import Fraction

PARAMS = {'links': ((Fraction(1, 2), Fraction(1, 3)), (Fraction(1, 5), Fraction(1, 8)), (Fraction(1, 3), Fraction(2, 1)), (Fraction(1, 8), Fraction(1, 7)))}
ANSWER = (20, 7)
VARIANTS = [{'links': ((Fraction(1, 2), Fraction(1, 3)), (Fraction(1, 5), Fraction(1, 8)))}, {'links': ((Fraction(2, 1), Fraction(3, 1)),)}, {'links': ((Fraction(1, 2), Fraction(1, 4)), (Fraction(3, 1), Fraction(1, 2)), (Fraction(1, 6), Fraction(1, 9)))}]


def solve(links=((Fraction(1, 2), Fraction(1, 3)), (Fraction(1, 5), Fraction(1, 8)), (Fraction(1, 3), Fraction(2, 1)), (Fraction(1, 8), Fraction(1, 7)))):
    r = Fraction(1)
    for p, q in links:
        r = r * p / q
    return (r.denominator, r.numerator)


def check(links=((Fraction(1, 2), Fraction(1, 3)), (Fraction(1, 5), Fraction(1, 8)), (Fraction(1, 3), Fraction(2, 1)), (Fraction(1, 8), Fraction(1, 7)))):
    for club in range(1, 10 ** 6):
        v = Fraction(club)
        for p, q in links:
            v = p * v / q
        if v.denominator == 1:
            from math import gcd
            g = gcd(club, int(v))
            return (club // g, int(v) // g)
    return None

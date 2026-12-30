"""ข้อ 14 — The 10 o'clock show has 63 child prices, the 11 o'clock show 54.

``check`` finds the child price by trying; m is the 630."""
from fractions import Fraction

PARAMS = {'m': 630}
ANSWER = 540
VARIANTS = [{'m': 1260}]


def solve(m=630):
    ten = 1 * 3 + 2 * 3 + 3 * 18
    eleven = 1 * 4 + 2 * 1 + 3 * 16
    return Fraction(m * eleven, ten)


def check(m=630):
    def pay(leaves):
        total = 0
        for stem, row in enumerate(leaves):
            for leaf in row:
                age = 10 * stem + int(leaf)
                total += 0 if age < 7 or age >= 65 else 1 if age < 14 else 2 if age < 20 else 3
        return total
    ten = pay(('677', '1445', '011', '22478', '1278', '566', '0117', '0'))
    eleven = pay(('138', '0238', '4589', '167', '3356', '024', '24559', '166'))
    price = next(p for p in range(1, 1000) if p * ten == m)
    return price * eleven


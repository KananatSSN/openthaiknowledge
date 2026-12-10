"""ข้อ 11 — direct: 50,000 yen; via dollars 312.5 × 158 = 49,375; via euros 270.27 × 184 ≈ 49,730: A > C > B (option 1).

The answer is the option. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'thb': 10000, 'usd': 32, 'eur': 37, 'jpy': (20, 100), 'u2j': 158, 'e2j': 184}
ANSWER = 1
VARIANTS = [{'e2j': 190}, {'u2j': 165}, {'jpy': (21, 100)}]


def solve(thb=10000, usd=32, eur=37, jpy=(20, 100), u2j=158, e2j=184):
    A = thb / Fraction(*jpy)
    B = Fraction(thb, usd) * u2j
    C = Fraction(thb, eur) * e2j
    order = tuple(sorted("ABC", key=lambda n: -{"A": A, "B": B, "C": C}[n]))
    opts = [("A", "C", "B"), ("A", "B", "C"), ("B", "A", "C"), ("C", "A", "B")]
    return opts.index(order) + 1 if order in opts else 0


def check(thb=10000, usd=32, eur=37, jpy=(20, 100), u2j=158, e2j=184):
    v = {"A": thb / (jpy[0] / jpy[1]), "B": thb / usd * u2j, "C": thb / eur * e2j}
    order = tuple(sorted(v, key=lambda n: -v[n]))
    opts = [("A", "C", "B"), ("A", "B", "C"), ("B", "A", "C"), ("C", "A", "B")]
    return opts.index(order) + 1 if order in opts else 0

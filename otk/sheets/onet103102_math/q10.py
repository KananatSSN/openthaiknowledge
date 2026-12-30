"""ข้อ 10 — 198 against 180: shop ข is 18 cheaper. The answer is the pair (shop, difference).

``check`` works with exact fractions; a is the 220."""
from fractions import Fraction

PARAMS = {'a': 220}
ANSWER = ('ข', 18)
VARIANTS = [{'a': 190}]


def solve(a=220):
    p, r = a * 90 / 100, 180
    return ('ข', p - r) if p > r else ('ก', r - p)


def check(a=220):
    price = {'ก': Fraction(a) * Fraction(9, 10), 'ข': Fraction(240 * 3, 4)}
    shop = min(price, key=price.get)
    return (shop, max(price.values()) - price[shop])


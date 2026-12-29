"""ข้อ 23 — Of the 8 results only (ขาว, แดง, ฟ้า) and (แดง, ฟ้า, ขาว) show three different colours: 1/4.

``check`` follows the coins one by one."""
from itertools import product

COINS = (('ขาว', 'แดง'), ('แดง', 'ฟ้า'), ('ฟ้า', 'ขาว'))
PARAMS = {'coins': COINS}
ANSWER = 0.25
VARIANTS = [{'coins': (('ขาว', 'แดง'), ('แดง', 'ฟ้า'), ('ฟ้า', 'ฟ้า'))}, {'coins': (('ขาว', 'แดง'), ('ฟ้า', 'เขียว'), ('ฟ้า', 'ขาว'))}]


def solve(coins=COINS):
    results = list(product(*coins))
    return sum(len(set(r)) == 3 for r in results) / len(results)


def check(coins=COINS):
    first, second, third = coins
    chance = 0
    for a in first:
        for b in second:
            if b != a:
                chance += sum(c not in (a, b) for c in third) / 8
    return chance

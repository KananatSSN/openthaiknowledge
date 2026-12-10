"""ข้อ 7 — 2100 buys 16 boxes (2020 baht) of 850 mL: 13600 mL fills 24 bottles of 550 mL, sold for 2520: profit 500.

The answer is the profit on the money spent. Prices are in satang. ``check`` buys and bottles one at a time."""

from fractions import Fraction

PARAMS = {'price': 12625, 'box_ml': 850, 'money': 210000, 'bottle': 550, 'sell': 10500}
ANSWER = 500
VARIANTS = [{'sell': 11000}, {'money': 300000}, {'bottle': 500}]
NOTE = 'The profit is counted on the money actually spent (2020); counting the whole 2100 would give 420.'


def solve(price=12625, box_ml=850, money=210000, bottle=550, sell=10500):
    boxes = money // price
    bottles = boxes * box_ml // bottle
    v = Fraction(bottles * sell - boxes * price, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(price=12625, box_ml=850, money=210000, bottle=550, sell=10500):
    m, boxes = money, 0
    while m >= price:
        m -= price
        boxes += 1
    juice, bottles = boxes * box_ml, 0
    while juice >= bottle:
        juice -= bottle
        bottles += 1
    return (bottles * sell - boxes * price) / 100

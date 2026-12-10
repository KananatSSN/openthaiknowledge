"""ข้อ 25 — shop Oh sells at 70% of 15 = 10.50, shop Kaew at 9.75: Kaew is 0.75 baht cheaper (option 1).

The answer is (cheaper shop, baht). Prices are in satang. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'tag': 1500, 'kaew': 975, 'off': 30}
ANSWER = ("แก้ว", 0.75)
VARIANTS = [{'kaew': 1100}, {'off': 40}, {'tag': 2000, 'kaew': 1300}]


def solve(tag=1500, kaew=975, off=30):
    oh = Fraction(tag * (100 - off), 100)
    d = oh - kaew
    return ("แก้ว" if d > 0 else "โอ๋", float(abs(d) / 100))


def check(tag=1500, kaew=975, off=30):
    oh = tag / 100 * (1 - off / 100)
    k = kaew / 100
    return ("แก้ว" if k < oh else "โอ๋", round(abs(oh - k), 9))

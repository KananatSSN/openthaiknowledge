"""ข้อ 11 — 159,400 ÷ 31.88 = $5,000; $4,000 spent leaves $1,000, sold for 32,000 baht at 32: a change of 0.12/31.88 ≈ 0.38%.

The answer is the change in percent to 2 decimal places. Rates are in satang. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'baht': 159400, 'rate': 3188, 'days': 5, 'spend': 800, 'back': 32000}
ANSWER = 0.38
VARIANTS = [{'back': 32100}, {'spend': 700, 'back': 47900}, {'days': 4, 'back': 63500}]
TOL = 1e-9
NOTE = 'Variants change the money back or the spend; the percentage is rounded to two decimal places.'


def solve(baht=159400, rate=3188, days=5, spend=800, back=32000):
    usd = Fraction(baht * 100, rate)
    left = usd - days * spend
    new = Fraction(back * 100) / left
    v = (new - rate) * 100 / rate
    return float(int(v * 100 + Fraction(1, 2))) / 100


def check(baht=159400, rate=3188, days=5, spend=800, back=32000):
    usd = baht / (rate / 100)
    left = usd - days * spend
    new = back / left * 100
    return round((new - rate) / rate * 100 + 1e-12, 2)

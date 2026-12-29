"""ข้อ 17 — b = 100a, and 40,000a − 200b = 20,000a = 100,000 gives a = 5, b = 500: 450,000 − 150,000 = 300,000.

``check`` uses ax(x − 100)."""
from fractions import Fraction

PARAMS = {'even': 100, 'x': 200, 'gain': 100000, 'ask': 300}
ANSWER = 300000
VARIANTS = [{'ask': 400}, {'gain': 60000}, {'even': 50, 'x': 100}]


def solve(even=100, x=200, gain=100000, ask=300):
    # a·even² = b·even and a·x² − b·x = gain
    a = Fraction(gain, x * x - even * x)
    b = a * even
    return a * ask ** 2 - b * ask


def check(even=100, x=200, gain=100000, ask=300):
    return Fraction(gain * ask * (ask - even), x * (x - even))

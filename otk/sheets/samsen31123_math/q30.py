"""ข้อ 30 — she receives 30 + 60 and spends 52 + 36 + 9·52/12 = 127, ending with 17: she began with 54.

The answer is her first money. ``check`` tries every amount."""

from fractions import Fraction

PARAMS = {'mom': 30, 'pens': (13, 4), 'book': (45, 20), 'pencils': (52, 9), 'left': 17}
ANSWER = 54
VARIANTS = [{'left': 30}, {'mom': 40}, {'pencils': (60, 6)}]


def solve(mom=30, pens=(13, 4), book=(45, 20), pencils=(52, 9), left=17):
    spent = pens[0] * pens[1] + Fraction(book[0] * (100 - book[1]), 100) + Fraction(pencils[0] * pencils[1], 12)
    v = left + spent - 3 * mom
    return int(v) if v.denominator == 1 else float(v)


def check(mom=30, pens=(13, 4), book=(45, 20), pencils=(52, 9), left=17):
    for x in range(0, 10 ** 4):
        m = Fraction(x) + mom + 2 * mom
        m -= pens[0] * pens[1]
        m -= book[0] - Fraction(book[0] * book[1], 100)
        m -= Fraction(pencils[0], 12) * pencils[1]
        if m == left:
            return x
    return None

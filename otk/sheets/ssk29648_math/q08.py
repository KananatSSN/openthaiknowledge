"""ข้อ 1.8 — matching places: a = 1, b = 5, c = 9, d = 1, e = 0, f = 3; with abc the product 45, 45 + (1 − 3)⁰ = 46.

The answer is the value. ``abc`` is read as a × b × c (the number 159 gives 160, not a choice). ``check`` reads digits by division."""

from fractions import Fraction

PARAMS = {'num': (159103, 1000)}
ANSWER = 46
VARIANTS = [{'num': (259203, 1000)}, {'num': (147252, 1000)}, {'num': (159113, 1000)}]
NOTE = 'abc is read as the product a × b × c.'


def solve(num=(159103, 1000)):
    s = str(num[0])
    a, b, c, d, e, f = (int(ch) for ch in s)
    return a * b * c + (d - f) ** e


def check(num=(159103, 1000)):
    x = Fraction(*num)
    a = int(x // 100)
    b = int(x // 10 % 10)
    c = int(x % 10)
    fr = x - int(x)
    d = int(fr * 10)
    e = int(fr * 100) % 10
    f = int(fr * 1000) % 10
    return a * b * c + (d - f) ** e

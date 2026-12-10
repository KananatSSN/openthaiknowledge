"""ข้อ 14 — in 75.382 the underlined 8 is in the hundredths place and is worth 0.08 (option 3).

The number is given as a digit string and the underlined digit by its position in that string (0-based). The answer is (place name, value). ``solve`` counts places from the decimal point; ``check`` uses Decimal's exponent."""

from fractions import Fraction

PARAMS = {'num': '75.382', 'pos': 4}
ANSWER = ("ส่วนร้อย", 0.08)
VARIANTS = [{'pos': 3}, {'pos': 0}, {'num': '406.159', 'pos': 6}]


def solve(num='75.382', pos=4):
    point = num.index(".")
    k = point - pos - 1 if pos < point else point - pos
    place = 10 ** k if k >= 0 else Fraction(1, 10 ** -k)
    names = {1: "หน่วย", 10: "สิบ", 100: "ร้อย", Fraction(1, 10): "ส่วนสิบ", Fraction(1, 100): "ส่วนร้อย", Fraction(1, 1000): "ส่วนพัน"}
    v = int(num[pos]) * place
    return (names[place], int(v) if v.denominator == 1 else float(v))


def check(num='75.382', pos=4):
    from decimal import Decimal
    digits = num.replace(".", "")
    idx = pos if pos < num.index(".") else pos - 1
    exp = Decimal(num).as_tuple().exponent
    e = exp + (len(digits) - 1 - idx)
    names = {0: "หน่วย", 1: "สิบ", 2: "ร้อย", -1: "ส่วนสิบ", -2: "ส่วนร้อย", -3: "ส่วนพัน"}
    v = Decimal(num[pos]).scaleb(e)
    return (names[e], int(v) if e >= 0 else float(v))

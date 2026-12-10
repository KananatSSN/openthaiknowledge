"""ข้อ 4 — 500.00 baht = 50,000 satang is more than 500 satang (option 1).

Each option is (amount, unit, relation, amount, unit) with units "บาท" or "สตางค์". The answer is the 1-based true option. ``check`` converts everything to satang as integers."""

from fractions import Fraction

PARAMS = {'opts': [(500.0, 'บาท', '>', 500, 'สตางค์'), (500.0, 'บาท', '<', 500, 'สตางค์'), (500.25, 'บาท', '<', 500, 'บาท'), (500.0, 'บาท', '==', 500, 'สตางค์')]}
ANSWER = 1
VARIANTS = [{'opts': [(5.0, 'บาท', '>', 500, 'สตางค์'), (5.0, 'บาท', '<', 500, 'สตางค์'), (500.25, 'บาท', '<', 500, 'บาท'), (5.0, 'บาท', '==', 500, 'สตางค์')]}, {'opts': [(500.0, 'บาท', '<', 500, 'สตางค์'), (500.25, 'บาท', '>', 500, 'บาท'), (500.25, 'บาท', '<', 500, 'บาท'), (500.0, 'บาท', '==', 500, 'สตางค์')]}, {'opts': [(2.0, 'บาท', '>', 500, 'สตางค์'), (2.0, 'บาท', '>', 150, 'สตางค์'), (1.25, 'บาท', '<', 1, 'บาท'), (3.0, 'บาท', '==', 30, 'สตางค์')]}]


def solve(opts=[(500.0, 'บาท', '>', 500, 'สตางค์'), (500.0, 'บาท', '<', 500, 'สตางค์'), (500.25, 'บาท', '<', 500, 'บาท'), (500.0, 'บาท', '==', 500, 'สตางค์')]):
    def val(x, u):
        return Fraction(str(x)) * (1 if u == "บาท" else Fraction(1, 100))
    ok = []
    for i, (a, ua, r, b, ub) in enumerate(opts):
        x, y = val(a, ua), val(b, ub)
        if {"<": x < y, ">": x > y, "==": x == y}[r]:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None


def check(opts=[(500.0, 'บาท', '>', 500, 'สตางค์'), (500.0, 'บาท', '<', 500, 'สตางค์'), (500.25, 'บาท', '<', 500, 'บาท'), (500.0, 'บาท', '==', 500, 'สตางค์')]):
    ok = []
    for i, (a, ua, r, b, ub) in enumerate(opts):
        x = round(a * 100) if ua == "บาท" else round(a)
        y = round(b * 100) if ub == "บาท" else round(b)
        if (r == "<" and x < y) or (r == ">" and x > y) or (r == "==" and x == y):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None

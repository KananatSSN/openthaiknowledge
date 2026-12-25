"""ข้อ 11 — the six numbers add to 48; the median is 10 when x ≥ 10, and then x = 70 − 48 = 22. The other cases give nothing.

``data`` holds the six. The answer lists the possible x. ``check`` tries every sixth."""
from fractions import Fraction

PARAMS = {'data': (3, 2, 11, 10, 13, 9)}
ANSWER = (22,)
VARIANTS = [{'data': (1, 2, 3, 4, 5, 6)}, {'data': (0, 1, 5, 8, 9, 10)}, {'data': (1, 1, 2, 9, 30, 40)}]


def solve(data):
    low, high = sorted(data)[2:4]
    s = sum(data)
    out = set()
    if 7 * low - s <= low:
        out.add(7 * low - s)
    if 7 * high - s >= high:
        out.add(7 * high - s)
    if low <= Fraction(s, 6) <= high:
        out.add(Fraction(s, 6))
    return tuple(sorted(out))


def check(data):
    out = []
    for k in range(-3000, 3001):                          # in sixths
        row = sorted([6 * v for v in data] + [k])
        if sum(row) == 7 * row[3]:
            out.append(Fraction(k, 6))
    return tuple(out)

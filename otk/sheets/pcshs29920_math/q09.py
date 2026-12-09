"""ข้อ 1.9 — Nid 1250, Noi 1130, Kaew 1400, Talay 2800: total 6580, average 1645 baht.

The answer is the average. ``check`` lists the amounts."""

from fractions import Fraction

PARAMS = {'nid': 1250, 'less': 120, 'more': 270, 'k': 2}
ANSWER = 1645
VARIANTS = [{'nid': 1500}, {'more': 350}, {'k': 3}]


def solve(nid=1250, less=120, more=270, k=2):
    v = Fraction(nid + (nid - less) + (1 + k) * (nid - less + more), 4)
    return int(v) if v.denominator == 1 else float(v)


def check(nid=1250, less=120, more=270, k=2):
    noi = nid - less
    kaew = noi + more
    talay = k * kaew
    v = Fraction(sum([nid, noi, kaew, talay]), 4)
    return int(v) if v.denominator == 1 else float(v)

"""ข้อ 23 — Prices 108, 15, 20, 48 against 121, 18, 25, 60: 224/191 = 117.27% (117.277…).

``check`` works with fractions; per is the number of bottles in the pack."""
from fractions import Fraction

PARAMS = {'per': 12}
ANSWER = 22400 / 191
VARIANTS = [{'per': 6}]


def solve(per=12):
    return 100 * (121 + 60 + (216 + 300) / per) / (108 + 48 + (180 + 240) / per)


def check(per=12):
    table = {'pen': (108, 121, 1), 'ink': (180, 216, per), 'eraser': (240, 300, per), 'pencil': (48, 60, 1)}
    base, now = (sum(Fraction(row[k], row[2]) for row in table.values()) for k in (0, 1))
    return float(now / base * 100)

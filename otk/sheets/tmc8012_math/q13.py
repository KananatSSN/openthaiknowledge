"""ข้อ 13 — Dividing by (log 6)²: (x − 2log₆ 2)(x − 2log₆ 3) < 0, so A = (log₆ 4, log₆ 9) and the end 2/log₃ 6 = log₆ 9 is not in A.

``check`` puts the options into the inequality; closed = True writes ≤."""
from math import log10

PARAMS = {'closed': False}
ANSWER = '2/log_3 6'
VARIANTS = [{'closed': True}]


def solve(closed=False):
    inside = {'1/log_5 6': 5, 'log_6 7': 7, '3 log_6 2': 8, '2/log_3 6': 9, '1': 6}
    return ', '.join(k for k, v in inside.items() if not (4 <= v <= 9 if closed else 4 < v < 9)) or 'ไม่มี'


def check(closed=False):
    six, two, three = log10(6), log10(2), log10(3)
    options = {'1/log_5 6': log10(5) / six, 'log_6 7': log10(7) / six, '3 log_6 2': 3 * two / six, '2/log_3 6': 2 * three / six, '1': 1}
    out = []
    for name, x in options.items():
        v = (x * six) ** 2 - 2 * six ** 2 * x + 4 * two * three
        if not (v <= 1e-12 if closed else v < -1e-12):
            out.append(name)
    return ', '.join(out) or 'ไม่มี'

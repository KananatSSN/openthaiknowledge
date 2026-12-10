"""ข้อ 19 — the cat gains 5 m an hour, so the 1 m lead takes 12 minutes: 13.52 + 12 min = 14.04 (option 3).

The answer is the option. ``opts`` are the choices in minutes after the start. ``check`` steps second by second."""

from fractions import Fraction

PARAMS = {'mouse': 115, 'cat': 120, 'lead': 1, 'opts': (6, 8, 12, 23)}
ANSWER = 3
VARIANTS = [{'cat': 125}, {'lead': 2, 'opts': (6, 8, 24, 23)}, {'mouse': 110, 'opts': (6, 8, 12, 4)}]


def solve(mouse=115, cat=120, lead=1, opts=(6, 8, 12, 23)):
    mins = Fraction(lead * 60, cat - mouse)
    return opts.index(mins) + 1 if mins in opts else None


def check(mouse=115, cat=120, lead=1, opts=(6, 8, 12, 23)):
    t = 0
    while cat * t < mouse * t + lead * 3600:
        t += 1
    m = t / 60
    return opts.index(m) + 1 if m in opts else None

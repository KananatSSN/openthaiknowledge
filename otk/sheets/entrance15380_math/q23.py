"""ข้อ 23 — 3x = 2 + x² gives x = 1 or 2, and a(3 − a) = 2 for both.

``check`` tests quarters in the printed equation."""
from math import exp, log

PARAMS = {'s': 3, 'p': 2}
ANSWER = 0.5
VARIANTS = [{'s': 5, 'p': 4}, {'s': 9, 'p': 8}]


def solve(s=3, p=2):
    return log(p) / log(4)


def check(s=3, p=2):
    roots = [k / 4 for k in range(1, 4 * s) if abs(s * k / 4 * log(10) - p * log(10) - log(exp((k / 4) ** 2 * log(10)))) < 1e-9]
    values = {round(log(a) / log(4) + log(s - a) / log(4), 9) for a in roots}
    out, = values
    return out

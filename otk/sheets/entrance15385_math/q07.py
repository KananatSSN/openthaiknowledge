"""ข้อ 7 — log(ab)/log b = 1 + log_b a.

``check`` evaluates the options at several a and b."""
from math import log, log10

PARAMS = {'below': 'b'}                         # f⁻¹(b) or f⁻¹(a) below
ANSWER = '3'
VARIANTS = [{'below': 'a'}]


def solve(below='b'):
    return '3' if below == 'b' else '4'


def check(below='b'):
    left = {1, 2, 3, 4}
    for a, b in ((2, 7), (30, 4), (1.5, 90)):
        v = log10(a * b) / log10(b if below == 'b' else a)
        options = (log10(a), 1 + log10(a), 1 + log(a) / log(b), 1 + log(b) / log(a))
        left &= {i for i, o in enumerate(options, 1) if abs(o - v) < 1e-9}
    return ', '.join(map(str, sorted(left)))

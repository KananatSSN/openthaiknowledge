"""ข้อ 13 — With u = 8 − √63 and 8 + √63 = 1/u the five numbers are ±2 log u only: two elements.

``check`` compares the values; n is the 63 under the root."""
from math import log10, sqrt

PARAMS = {'n': 63}
ANSWER = 2
VARIANTS = [{'n': 60}]


def solve(n=63):
    # without (8 − √n)(8 + √n) = 1 only the first and third agree
    return 2 if n == 63 else 4


def check(n=63):
    p, q = 8 - sqrt(n), 8 + sqrt(n)
    values = []
    for v in (2 * log10(p), 2 * log10(q), log10((sqrt(n) - 8) ** 2), log10(q / p), log10(p / q)):
        if all(abs(v - w) > 1e-9 for w in values):
            values.append(v)
    return len(values)

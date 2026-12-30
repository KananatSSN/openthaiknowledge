"""ข้อ 22 — With natural logarithms T, M, C and I the value is (C + T)/(4M) = 2M/(4M) = 0.5.

``check`` evaluates for several sequences; e is the exponent 2 in the base t²."""
from math import log

PARAMS = {'e': 2}
ANSWER = 0.5
VARIANTS = [{'e': 1}]


def solve(e=2):
    # e = 1 with √t replaced by t doubles both terms
    return 1 / e


def check(e=2):
    values = set()
    for i, t, q in ((3, 2, 1.5), (7, 1.2, 4), (1.5, 9, 2)):
        T, M, C, u = log(t), log(t * q), log(t * q * q), log(i)
        top = u / M * (C / (e * T) - T / e / C)
        values.add(round(top / (2 * u / T - 2 * u / C), 9))
    assert len(values) == 1
    return values.pop()

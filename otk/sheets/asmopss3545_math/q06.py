"""ข้อ 6 — 1/log₇ 6 = log₆ 7 and so on: the logarithms telescope to log₆ 7776 = 5, and there are 7770 factors 3. The key has 15, which counts the 3 only once.

``check`` adds the logarithms of all the factors."""
from math import exp, log

PARAMS = {'last': 7776}
ANSWER = '5·3^7770'
VARIANTS = [{'last': 1296}]


def solve(last=7776):
    k = 0
    while 6 ** k < last:
        k += 1
    assert 6 ** k == last
    return f'{k}·3^{last - 6}'


def check(last=7776):
    bases = range(7, last + 1)
    k = exp(sum(log(log(b) / log(b - 1)) for b in bases))
    assert abs(k - round(k)) < 1e-6
    return f'{round(k)}·3^{len(bases)}'

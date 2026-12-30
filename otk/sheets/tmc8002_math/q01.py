"""ข้อ 1 — 500 = 2² · 5³, so the logarithm is 2a + 3b.

``check`` compares the options in value; N is the 500."""
from math import log

PARAMS = {'N': 500}
ANSWER = '2a + 3b'
VARIANTS = [{'N': 200}]


def solve(N=500):
    twos = fives = 0
    while N % 2 == 0:
        N //= 2
        twos += 1
    while N % 5 == 0:
        N //= 5
        fives += 1
    return f'{twos}a + {fives}b'


def check(N=500):
    a, b = log(2) / log(2564), log(5) / log(2564)
    options = {'a² + 3b': a * a + 3 * b, '3a + 2b': 3 * a + 2 * b, '3a + 3b': 3 * a + 3 * b, '2a + 2b': 2 * a + 2 * b, '2a + 3b': 2 * a + 3 * b}
    return ', '.join(k for k, v in options.items() if abs(v - log(N) / log(2564)) < 1e-12)

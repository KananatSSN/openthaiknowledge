"""ข้อ 43 — a = −(1/2 + 1/4 + …) = −1 and b = 1/2 + 1/4 + … = 1.

``check`` adds the terms."""
from math import log, log2

PARAMS = {'q': 0.5}                             # the bases q², q⁴, q⁸, …
ANSWER = 0
VARIANTS = [{'q': 0.25}]


def solve(q=0.5):
    return 1 / log2(q) + 1


def check(q=0.5):
    a = sum(log(2) / (2 ** n * log(q)) for n in range(1, 60))
    b = sum(2 ** -log2(2 ** n) for n in range(1, 60))
    return a + b

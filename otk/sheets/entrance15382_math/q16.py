"""ข้อ 16 — on the whole circle x = 0 has y = ±4; with y ≥ 0 each x has one y.

``check`` counts the values of y allowed for each x."""
from math import sqrt

PARAMS = {'low': -4}                            # A = [low, 4]
ANSWER = '3'
VARIANTS = [{'low': 0}]


def _which(a, b):
    return {(True, True): '1', (True, False): '2', (False, True): '3', (False, False): '4'}[a, b]


def solve(low=-4):
    return _which(low >= 0, True)


def check(low=-4):
    def single(lo):
        for k in range(8 * lo, 33):
            r = sqrt(16 - (k / 8) ** 2)
            if len({y for y in (r, 0 - r) if lo <= y <= 4}) > 1:
                return False
        return True
    return _which(single(low), single(0))

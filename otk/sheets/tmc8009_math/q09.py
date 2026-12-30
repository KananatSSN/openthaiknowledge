"""ข้อ 9 — (1 + x/100)(1 − x/100) = 0.64 gives x = 60.

``check`` follows the price; loss is the 36 per cent."""
from math import isqrt

PARAMS = {'loss': 36}
ANSWER = 60
VARIANTS = [{'loss': 64}]


def solve(loss=36):
    return isqrt(100 * loss)


def check(loss=36):
    for x in range(1, 100):
        price = x * (100 + x)                               # in hundredths of a baht
        if price * (100 - x) == 100 * x * (100 - loss):
            return x


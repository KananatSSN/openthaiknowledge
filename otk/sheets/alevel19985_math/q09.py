"""ข้อ 9 — In degrees: sin 170 = sin 10, cos 130 = −sin 40 and sin 140 = sin 40, so everything cancels to 0.

``a`` and ``b`` are the 10° and 40°; ``k`` multiplies the last term. ``check`` adds the four values."""
import math

PARAMS = {'a': 10, 'b': 40, 'k': 1}
ANSWER = 0
VARIANTS = [{'k': 2}, {'k': -1}, {'a': 25, 'b': 15, 'k': 3}]


def solve(a=10, b=40, k=1):
    return (1 - k) * math.sin(math.radians(a))


def check(a=10, b=40, k=1):
    s, c = (lambda t: math.sin(math.radians(t))), (lambda t: math.cos(math.radians(t)))
    return s(180 - a) + c(90 + b) + s(180 - b) - k * s(a)

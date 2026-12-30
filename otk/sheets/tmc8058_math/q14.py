"""ข้อ 14 — 45° is one of the angles, and log tan 45° = 0: the product is 0.

``check`` multiplies the logarithms; step is the distance between the angles, from step° to below 90°."""
from math import log10, radians, tan

PARAMS = {'step': 3}
ANSWER = 0
VARIANTS = [{'step': 2}]


def solve(step=3):
    if 45 % step == 0:
        return 0
    # log tan(90° − t) = −log tan t pairs the factors
    product = 1.0
    for t in range(step, 45, step):
        product *= -log10(tan(radians(t))) ** 2
    return product


def check(step=3):
    product = 1.0
    for t in range(step, 90, step):
        product *= log10(tan(radians(t)))
    return 0 if abs(product) < 1e-13 else product

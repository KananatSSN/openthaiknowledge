"""ข้อ 14 — sin B = AC·sin A/BC = 3/5, B acute so cos B = 4/5; cos C = −cos(A + B) = 2/5 + 3√3/10 = (4 + 3√3)/10.

The answer is cos C. ``check`` finds AB by the law of cosines and then cos C the same way."""

import math

PARAMS = {'b': 2 * math.sqrt(3), 'a': 5, 'A': 120}
ANSWER = (4 + 3 * math.sqrt(3)) / 10
VARIANTS = [{'A': 135}, {'b': 3, 'a': 7}, {'b': 1, 'a': 4, 'A': 100}]


def solve(b=2 * math.sqrt(3), a=5, A=120):
    sA, cA = math.sin(math.radians(A)), math.cos(math.radians(A))
    sB = b * sA / a
    cB = math.sqrt(1 - sB * sB)                     # A is obtuse, so B is acute
    return -(cA * cB - sA * sB)


def check(b=2 * math.sqrt(3), a=5, A=120):
    # a² = c² + b² − 2bc cos A  ⇒  c² − 2b cos A · c + b² − a² = 0
    cA = math.cos(math.radians(A))
    c = (2 * b * cA + math.sqrt(4 * b * b * cA * cA - 4 * (b * b - a * a))) / 2
    return (a * a + b * b - c * c) / (2 * a * b)

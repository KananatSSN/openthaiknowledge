"""ข้อ 12 — sin B = sin 60°/√6, sin² B = ⅛ and cos 2B = 1 − ¼ = ¾.

``a2`` is BC². ``check`` finds AB first and then uses the cosine rule."""
import math
from fractions import Fraction

PARAMS = {'a2': 6}
ANSWER = Fraction(3, 4)
VARIANTS = [{'a2': 3}, {'a2': 1}, {'a2': 12}]


def solve(a2):
    return 1 - 2 * Fraction(3, 4) / a2


def check(a2):
    c = (1 + math.sqrt(4 * a2 - 3)) / 2                   # a² = 1 + c² − c
    return math.cos(2 * math.acos(max(-1, min(1, (a2 + c * c - 1) / (2 * math.sqrt(a2) * c)))))

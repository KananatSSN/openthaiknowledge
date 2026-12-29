"""ข้อ 26 — 2ˣ⁺ʸ = 2ˣ·2ʸ = 5·7 = 35.

``check`` finds x and y with logarithms."""
import math

PARAMS = {'a': 5, 'b': 7}
ANSWER = 35
VARIANTS = [{'a': 3}, {'b': 11}, {'a': 6, 'b': 9}]


def solve(a=5, b=7):
    return a * b


def check(a=5, b=7):
    return 2 ** (math.log2(a) + math.log2(b))

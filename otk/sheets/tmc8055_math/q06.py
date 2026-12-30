"""ข้อ 6 — Congruent triangles are similar with the ratio 1; similar triangles need not have the same size. One statement is true (options ก and ข
both say that).

``check`` looks for counterexamples among small triangles; largest is the longest side that is tried."""
from fractions import Fraction

PARAMS = {'largest': 8}
ANSWER = 1
VARIANTS = [{'largest': 1}]


def solve(largest=8):
    # the second statement fails as soon as the triangle 1, 1, 1 and its double are both allowed
    return 1 if largest >= 2 else 2


def check(largest=8):
    r = range(1, largest + 1)
    triangles = [(a, b, c) for a in r for b in r for c in r if a <= b <= c < a + b]
    first = second = True
    for t in triangles:
        for u in triangles:
            similar = len({Fraction(x, y) for x, y in zip(t, u)}) == 1
            first &= similar or t != u
            second &= t == u or not similar
    return first + second


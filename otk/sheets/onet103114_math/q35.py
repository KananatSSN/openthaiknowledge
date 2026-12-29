"""ข้อ 35 — There are 200/25 = 8 gaps, each 200/8 = 25 cm higher, so the post before B is 275 cm.

``check`` lists the heights."""
from fractions import Fraction

PARAMS = {'a': 100, 'b': 300, 'apart': 200, 'gap': 25}
ANSWER = 275
VARIANTS = [{'b': 260}, {'gap': 20}, {'a': 80, 'apart': 300}]


def solve(a=100, b=300, apart=200, gap=25):
    return b - Fraction(b - a, apart // gap)


def check(a=100, b=300, apart=200, gap=25):
    places = list(range(0, apart + 1, gap))
    heights = [a + Fraction((b - a) * p, apart) for p in places]
    assert heights[-1] == b
    return heights[-2]

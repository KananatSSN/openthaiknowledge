"""ข้อ 13 — The posts are 0.375 km apart, and one stands at −0.125 km.

``check`` walks from post to post; p is the 1,250 m."""
from fractions import Fraction

PARAMS = {'p': 1250}
ANSWER = 125
VARIANTS = [{'p': 1400}]


def solve(p=1250):
    gap = Fraction(2000 - p, 2)
    rest = -p % gap
    return min(rest, gap - rest)


def check(p=1250):
    gap = (2000 - p) // 2
    posts = [-2000]
    while posts[-1] < 0:
        posts.append(posts[-1] + gap)
    return min(map(abs, posts))


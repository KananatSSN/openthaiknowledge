"""ข้อ 2 — 16 gaps and one more post.

``check`` puts up the posts one by one; d is the length of the road."""
from fractions import Fraction

PARAMS = {'d': 200}
ANSWER = 17
VARIANTS = [{'d': 250}]


def solve(d=200):
    return Fraction(d) / Fraction(25, 2) + 1


def check(d=200):
    posts, at = 1, 0
    while at < 2 * d:
        at += 25
        posts += 1
    return posts


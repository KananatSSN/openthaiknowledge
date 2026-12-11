"""ข้อ 9 — at least one activity is certain, so P(A ∪ B) = 1 and P(A ∩ B) = 0.7 + 0.6 − 1 = 0.3.

The answer is P(both). ``check`` fills the four regions of a probability Venn diagram."""

from fractions import Fraction as F

PARAMS = {'pa': F(7, 10), 'pb': F(3, 5)}
ANSWER = F(3, 10)
VARIANTS = [{'pa': F(9, 10)}, {'pb': F(1, 2), 'pa': F(1, 2)}, {'pa': F(4, 5), 'pb': F(4, 5)}]


def solve(pa=F(7, 10), pb=F(3, 5)):
    return pa + pb - 1


def check(pa=F(7, 10), pb=F(3, 5)):
    only_a = 1 - pb                                  # outside B means doing A only (P(neither) = 0)
    return pa - only_a

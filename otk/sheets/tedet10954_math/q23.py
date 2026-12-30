"""ข้อ 23 — Three with one digit each and six over a two-digit number.

``check`` builds the numbers from the cards; c lists the cards."""
from itertools import permutations
from fractions import Fraction

PARAMS = {'c': [4, 5, 8]}
ANSWER = 9
VARIANTS = [{'c': [2, 4, 8]}]


def solve(c=[4, 5, 8]):
    one = {Fraction(a, b) for a, b in permutations(c, 2) if a < b}
    two = {Fraction(a, 10 * b + d) for a, b, d in permutations(c)}
    return len(one | two)


def check(c=[4, 5, 8]):
    s = ''.join(map(str, c))
    nums = [x for x in range(1, 100) if len(set(str(x))) == len(str(x)) and set(str(x)) <= set(s)]
    pairs = [(x, y) for x in nums for y in nums if x < y and not set(str(x)) & set(str(y))]
    return sum(not any(x * v == u * y for u, v in pairs[:k]) for k, (x, y) in enumerate(pairs))


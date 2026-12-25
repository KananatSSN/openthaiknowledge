"""ข้อ 1 — ก is right (p → (p → s) is p → s). ข: for p and q false the left side is false and the right side true, so it is wrong.

``end`` is the word in the right side of ก, ``left`` the left side of ข. The answer is (ก, ข). ``check`` works with 0 and 1."""
from itertools import product

PARAMS = {'end': 'or', 'left': 'p and (q -> r)'}
ANSWER = (True, False)
VARIANTS = [{'end': 'and'}, {'left': 'q -> p'}, {'end': 'and', 'left': 'q -> p'}]


def solve(end, left):
    # the right side of ข is q → p, as p ∧ r already gives p
    return end == 'or', left == 'q -> p'


def check(end, left):
    first = second = True
    for p, q, r in product((0, 1), repeat=3):
        e = max(q, r) if end == 'or' else q * r
        first &= (p <= (p <= max(q, r))) == (p <= e)
        v = p * (q <= r) if left == 'p and (q -> r)' else (q <= p)
        second &= v == max(q <= p, 1 - (p <= 1 - r))
    return first, second

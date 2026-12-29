"""ข้อ 2 — A − B = {a, b} and B − A = {d, e, g} have 2 + 3 = 5 members together.

``check`` counts the members in exactly one of the sets."""

PARAMS = {'A': 'abc', 'B': 'cdeg'}
ANSWER = 5
VARIANTS = [{'A': 'abcd'}, {'B': 'cde'}, {'A': 'ab', 'B': 'abf'}]


def solve(A='abc', B='cdeg'):
    A, B = set(A), set(B)
    return len((A - B) | (B - A))


def check(A='abc', B='cdeg'):
    return sum((x in A) + (x in B) == 1 for x in 'abcdefg')

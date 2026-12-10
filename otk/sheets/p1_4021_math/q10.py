"""ข้อ 10 — only 6 fits between 8 and 5 going from greatest to least (option 2).

The answer is the option that lies strictly between b and a (a > b). ``check`` walks down from a to b."""

PARAMS = {'a': 8, 'b': 5, 'opts': [4, 6, 9]}
ANSWER = 6
VARIANTS = [{'opts': [4, 7, 9]}, {'a': 9, 'b': 7, 'opts': [6, 8, 10]}, {'a': 6, 'b': 2, 'opts': [1, 7, 3]}]


def solve(a=8, b=5, opts=[4, 6, 9]):
    hits = [x for x in opts if b < x < a]
    return hits[0] if len(hits) == 1 else None


def check(a=8, b=5, opts=[4, 6, 9]):
    hits = [x for x in opts if x in range(a - 1, b, -1)]
    return hits[0] if len(hits) == 1 else None

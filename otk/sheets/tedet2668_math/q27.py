"""ข้อ 27 — Another figure and another pattern: 2 · 2.

``check`` tries all buttons on the other three places; p is the number of figures and patterns."""
from itertools import product

PARAMS = {'p': (3, 3)}
ANSWER = 4
VARIANTS = [{'p': (3, 4)}]


def solve(p=(3, 3)):
    return (p[0] - 1) * (p[1] - 1)


def check(p=(3, 3)):
    buttons = list(product(range(p[0]), range(p[1])))
    figure = lambda x, y: x[1] == y[1] and x[0] != y[0]
    pattern = lambda x, y: x[0] == y[0] and x[1] != y[1]
    start = (0, 0)
    found = set()
    for right in buttons:
        for below in buttons:
            if figure(start, right) and pattern(start, below):
                found |= {x for x in buttons if pattern(right, x) and figure(below, x)}
    return len(found)


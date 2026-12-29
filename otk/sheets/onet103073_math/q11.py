"""ข้อ 11 — S must lie inside T, and T must meet P, while S and P stay apart: only diagram 3.

Each diagram is written as (S inside T, T meets P, S meets P). The answer is the number of the diagram.
``check`` strikes out the diagrams against each statement."""

DIAGRAMS = ((True, True, True), (False, True, True), (True, True, False), (False, True, True), (True, False, False))
PARAMS = {'diagrams': DIAGRAMS}
ANSWER = 3
VARIANTS = [{'diagrams': DIAGRAMS[1:]}, {'diagrams': DIAGRAMS[2:]}]


def solve(diagrams=DIAGRAMS):
    n, = [i for i, d in enumerate(diagrams, 1) if d == (True, True, False)]
    return n


def check(diagrams=DIAGRAMS):
    left = set(range(1, len(diagrams) + 1))
    left -= {i for i, d in enumerate(diagrams, 1) if not d[0]}           # against the first reason
    left -= {i for i, d in enumerate(diagrams, 1) if not d[1]}           # against the second
    left -= {i for i, d in enumerate(diagrams, 1) if d[2]}               # here the conclusion is true
    n, = left
    return n

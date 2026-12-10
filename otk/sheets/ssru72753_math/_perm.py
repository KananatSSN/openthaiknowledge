"""Permutation products written as printed, composed right to left (the rightmost cycle acts first), as this course's printed keys do
(ssru72751). ``by_tuples`` multiplies tuples; ``by_tracing`` follows each point through the cycles one at a time."""

from math import lcm

from otk.sheets.ssru72745_math._grp import compose, cycle


def by_tuples(n, cycles):
    out = tuple(range(n))
    for c in cycles:
        out = compose(out, cycle(n, *c))
    return out


def by_tracing(n, cycles):
    def image(p):
        for c in reversed(cycles):
            if p in c:
                p = c[(c.index(p) + 1) % len(c)]
        return p

    return tuple(image(i + 1) - 1 for i in range(n))


def order(p):
    seen, out = set(), 1
    for s in range(len(p)):
        if s in seen:
            continue
        length, x = 0, s
        while x not in seen:
            seen.add(x)
            x, length = p[x], length + 1
        out = lcm(out, length)
    return out


def power(p, k):
    out = tuple(range(len(p)))
    for _ in range(k % order(p)):
        out = compose(out, p)
    return out

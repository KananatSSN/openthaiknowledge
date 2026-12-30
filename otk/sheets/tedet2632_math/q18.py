"""ข้อ 18 — The spinosaurus is longer than the longest of the others. The answer is the option number.

``check`` strikes out everyone who is shorter than another; o lists the lengths, None for the one longer than the second."""
PARAMS = {'o': (800, 1000, 900, None, 990)}
ANSWER = 4
VARIANTS = [{'o': (800, 1000, None, 900, 990)}]


def solve(o=(800, 1000, 900, None, 990)):
    known = [v for v in o if v]
    assert max(known) == o[1]
    return o.index(None) + 1


def check(o=(800, 1000, 900, None, 990)):
    v = [w or o[1] + 1 for w in o]
    return next(k for k, a in enumerate(v, 1) if all(a >= b for b in v))


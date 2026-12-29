"""ข้อ 9 — B = (A ∪ B) − (A − B) = {1, 3} ∪ {4, 8}.

``check`` tests the options."""
PARAMS = {'both': (1, 3)}
ANSWER = 1
VARIANTS = [{'both': ()}]                       # B = {4, 8}
OPTIONS = ({1, 3, 4, 8}, {1, 3, 6, 8}, {2, 4, 6, 8}, {1, 3}, {4, 8})
A, ALL = {1, 2, 3, 6}, {1, 2, 3, 4, 6, 8}


def solve(both=(1, 3)):
    return OPTIONS.index((ALL - A) | set(both)) + 1


def check(both=(1, 3)):
    return next(i for i, b in enumerate(OPTIONS, 1) if A | b == ALL and A & b == set(both))

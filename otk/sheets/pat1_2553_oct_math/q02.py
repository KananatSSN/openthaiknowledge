"""ข้อ 2 — P(x) is x ≥ −1 and Q(x) is x > 3, so the given sentence is T ⇒ F, false. Only choice 2 (T ⇒ T) is true.

The universe is all x ≥ ``lo`` (None: every real x). The answer lists the choices with the other truth value. ``check`` uses sample numbers."""
PARAMS = {'lo': None}
ANSWER = (2,)
VARIANTS = [{'lo': -1}, {'lo': 4}, {'lo': 0}]


def solve(lo):
    all_p = lo is not None and lo >= -1
    all_q = lo is not None and lo > 3
    given = all_q                                         # some x has P, and some x has Q
    choices = (all_p, True, all_p, all_q)                 # (1) is true exactly when no x breaks P, as Q does hold for some x
    return tuple(i for i, c in enumerate(choices, 1) if c != given)


def check(lo):
    U = [k / 2 for k in range(-40, 41) if lo is None or k / 2 >= lo]
    P = lambda x: abs(x + 1) == x + 1
    Q = lambda x: x + 1 >= 0 and (x + 1) ** 0.5 > 2
    some, every = (lambda f: any(map(f, U))), (lambda f: all(map(f, U)))
    given = not some(P) or every(Q)
    choices = (not some(lambda x: not P(x)) or every(lambda x: not Q(x)), not some(P) or some(Q),
               not some(lambda x: P(x) and Q(x)) or every(P), not some(lambda x: P(x) or Q(x)) or every(Q))
    return tuple(i for i, c in enumerate(choices, 1) if c != given)

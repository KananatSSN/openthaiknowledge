"""ข้อ 10 — p is false and q, r are not both true, so in choice 4 the left side is true and the right side false.

``given`` are the values of the two sentences and ``want`` the value asked for. The answer lists the choices that always have it. ``solve`` uses
when each choice is false; ``check`` evaluates the printed forms."""
from itertools import product

PARAMS = {'given': (True, False), 'want': False}
ANSWER = (4,)
VARIANTS = [{'want': True}, {'given': (True, True)}, {'given': (False, True), 'want': True}]


def solve(given, want):
    rows = {(True, False): [(0, 0, 0), (0, 0, 1), (0, 1, 0)], (True, True): [(0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 1)],
            (False, True): [(1, 0, 0)]}[given]
    false = (lambda p, q, r: p and q and not r, lambda p, q, r: False, lambda p, q, r: p and q != r,
             lambda p, q, r: q + r < 2 and not (p and q + r))
    return tuple(i for i, f in enumerate(false, 1) if all(bool(f(*row)) != want for row in rows))


def check(given, want):
    to = lambda a, b: not a or b
    forms = (lambda p, q, r: not q or to(p, r), lambda p, q, r: to(not p, not p or q),
             lambda p, q, r: to(q or r, not p or (q and r)), lambda p, q, r: to(not q or not r, p and (q or r)))
    rows = [(p, q, r) for p, q, r in product((True, False), repeat=3) if (to(p, q or r), p or (q and r)) == given]
    return tuple(i for i, f in enumerate(forms, 1) if all(f(*row) == want for row in rows))

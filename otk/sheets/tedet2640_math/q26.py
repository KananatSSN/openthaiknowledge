"""ข้อ 26 — Alex 2, Phil 4, Amanda 5, Tommy 1, so Kevin 3. The answer is the option number.

``check`` tries all orders; o lists round and pointed beads."""
from itertools import permutations

PARAMS = {'o': ((6, 3), (5, 5), (6, 5), (5, 4), (3, 4))}
ANSWER = 3
VARIANTS = [{'o': ((6, 5), (5, 5), (6, 3), (5, 4), (3, 4))}]


def solve(o=((6, 3), (5, 5), (6, 5), (5, 4), (3, 4))):
    alex = next(t for t in o if t[0] == t[1])
    phil = next(t for t in o if t != alex and t[0] == alex[0])
    amanda = next(t for t in o if t != phil and t[1] == phil[1])
    tommy = next(t for t in o if sum(t) == sum(amanda) + 2)
    return next(k for k, t in enumerate(o, 1) if t != tommy and t[0] == tommy[0])


def check(o=((6, 3), (5, 5), (6, 5), (5, 4), (3, 4))):
    found = {o.index(k) + 1 for t, a, p, x, k in permutations(o) if sum(t) == sum(a) + 2 and p[0] == x[0] and a[1] == p[1] and x[0] == x[1] and k[0] == t[0]}
    return found.pop() if len(found) == 1 else None


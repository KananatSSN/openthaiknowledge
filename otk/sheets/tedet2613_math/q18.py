"""ข้อ 18 — Only 291 lies above 286.

``check`` tries all digits; a is Annie's 286 and u the last digit of Jamie."""
from itertools import product

PARAMS = {'a': 286, 'u': 1}
ANSWER = 291
VARIANTS = [{'a': 288, 'u': 7}]


def solve(a=286, u=1):
    ok = [200 + 10 * d + u for d in range(10) if 200 + 10 * d + u > a]
    return ok[0] if len(ok) == 1 else None


def check(a=286, u=1):
    found = set()
    for x, y, z in product(range(10), repeat=3):
        turns = [a, 200 + 10 * x + u, 304 + 10 * y, 170 + z]
        if sorted(turns)[-2] == turns[1]:
            found.add(turns[1])
    return found.pop() if len(found) == 1 else None


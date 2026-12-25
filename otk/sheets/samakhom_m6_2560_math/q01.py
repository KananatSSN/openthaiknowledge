"""ข้อ 1 — 1 is in no (1/n, 1 − 1/n], so that union is (0, 1) and choice 3 is wrong.

``ends`` says whether 0 and 1 belong to the set claimed in choice 3. The answer lists the wrong choices. ``check`` tests points against
many n."""
from fractions import Fraction

PARAMS = {'ends': (False, True)}
ANSWER = (3,)
VARIANTS = [{'ends': (False, False)}, {'ends': (True, True)}, {'ends': (True, False)}]


def solve(ends):
    return (3,) if any(ends) else ()


def check(ends):
    N = [Fraction(1, n) for n in range(1, 400)]
    X = [Fraction(k, 60) for k in range(-300, 301)]
    good = [True] * 4
    for x in X:
        good[0] &= any(-1 / u + u <= x < 1 / u - u for u in N)
        good[1] &= all(-u < x < u for u in N) == (x == 0)
        claimed = 0 < x < 1 or x == 0 and ends[0] or x == 1 and ends[1]
        good[2] &= any(u < x <= 1 - u for u in N) == claimed
        good[3] &= all(0 < x <= 1 + u for u in N) == all(0 < x < 1 + u for u in N)
    return tuple(i for i, v in enumerate(good, 1) if not v)

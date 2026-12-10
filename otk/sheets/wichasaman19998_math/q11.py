"""ข้อ 11 — ก: −2 + 5 = 3; ข: 5³ = 125 = (5√5)²; ค: ∛(3√3) = ∛(3^(3/2)) = √3; ง: ∛81 − ∛24 = 3∛3 − 2∛3 = ∛3,
whose cube is 3. All four hold.

The answer is how many hold, with ก claiming −2 + |−5| = s and ง claiming (∛u − ∛v)³ = t. ``solve`` reasons
exactly (u and v share a cube-free part); ``check`` evaluates in floating point."""

import math

PARAMS = {'s': 3, 'u': 81, 'v': 24, 't': 3}
ANSWER = 4
VARIANTS = [{'s': 7}, {'u': 54, 'v': 16, 't': 2}, {'t': 9}]


def _cube_split(n):                                   # n = c³·w with w cube-free
    c = max(k for k in range(1, n + 1) if n % (k ** 3) == 0)
    return c, n // c ** 3


def solve(s=3, u=81, v=24, t=3):
    good = (-2 + 5 == s) + 1 + 1                     # ข and ค are identities
    (cu, wu), (cv, wv) = _cube_split(u), _cube_split(v)
    if wu == wv:
        good += (cu - cv) ** 3 * wu == t
    return good


def check(s=3, u=81, v=24, t=3):
    good = math.isclose(-2 + abs(-5), s)
    good += math.isclose(abs(-5) ** 3, (5 * math.sqrt(5)) ** 2)
    good += math.isclose(math.sqrt(3), (3 * math.sqrt(3)) ** (1 / 3))
    good += math.isclose((u ** (1 / 3) - v ** (1 / 3)) ** 3, t)
    return good

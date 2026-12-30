"""ข้อ 4 — 106 = 64 + 32 + 8 + 2, so the exponents are 6, 5, 3, 1 and (6 + 5)(3 + 1) = 44.

``check`` searches the exponents; s is the sum."""
from itertools import combinations

PARAMS = {'s': 106}
ANSWER = 44
VARIANTS = [{'s': 92}]


def solve(s=106):
    bits = [k for k in range(s.bit_length()) if s >> k & 1]
    c, m, t, i = bits
    return (i + t) * (m + c)


def check(s=106):
    found = [(a + b) * (c + d) for d, c, b, a in combinations(range(1, 12), 4) if 2 ** a + 2 ** b + 2 ** c + 2 ** d == s]
    assert len(found) == 1
    return found[0]

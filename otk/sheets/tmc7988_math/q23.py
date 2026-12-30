"""ข้อ 23 — The boys are at the lower end and the border lies between equal scores with two equal boys: 13, 14, 14, 15, 16, 17 | 17, 18, 19: 3 girls.

``check`` tries every way to name the boys; s are the scores."""
from itertools import product

PARAMS = {'s': (13, 14, 14, 15, 16, 17, 17, 18, 19)}
ANSWER = 3
VARIANTS = [{'s': (13, 13, 14, 15, 15, 17, 18, 19, 20)}]


def solve(s=(13, 14, 14, 15, 16, 17, 17, 18, 19)):
    found = [len(s) - k for k in range(1, len(s)) if s[k - 1] == s[k] and any(s[j] == s[j + 1] for j in range(k - 1))]
    return found[0] if len(found) == 1 else tuple(found)


def check(s=(13, 14, 14, 15, 16, 17, 17, 18, 19)):
    found = set()
    for sex in product('BG', repeat=len(s)):
        b = [v for v, x in zip(s, sex) if x == 'B']
        g = [v for v, x in zip(s, sex) if x == 'G']
        if b and g and max(b) == min(g) and len(set(b)) < len(b):
            found.add(len(g))
    return found.pop() if len(found) == 1 else tuple(sorted(found))


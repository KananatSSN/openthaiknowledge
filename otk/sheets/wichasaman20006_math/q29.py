"""ข้อ 29 — a|b| + |a|b is 2ab when both are positive, −2|a||b| when both are negative, and 0 when the signs differ.
The six primes give 21 distinct products ab, so S has 21 + 21 + 1 = 43 elements.

``check`` forms every value directly."""
from itertools import combinations_with_replacement

PARAMS = {'A': (-13, -11, -7, -5, -3, -2, 2, 3, 5, 7, 11, 13)}
ANSWER = 43
VARIANTS = [{'A': (-3, -2, 2, 5)}, {'A': (1, 2, 3, 4)}, {'A': (-4, -1, 1, 2, 4)}]


def solve(A=(-13, -11, -7, -5, -3, -2, 2, 3, 5, 7, 11, 13)):
    pos = sorted({a for a in A if a > 0})
    neg = sorted({-a for a in A if a < 0})
    vals = {2 * a * b for a, b in combinations_with_replacement(pos, 2)}
    vals |= {-2 * a * b for a, b in combinations_with_replacement(neg, 2)}
    if (pos and neg) or 0 in A:
        vals.add(0)
    return len(vals)


def check(A=(-13, -11, -7, -5, -3, -2, 2, 3, 5, 7, 11, 13)):
    return len({a * abs(b) + abs(a) * b for a in A for b in A})

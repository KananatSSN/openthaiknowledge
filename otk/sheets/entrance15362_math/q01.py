"""ข้อ 1 — ab = 40 and a + b − 2|A ∩ B| = 7 leave 5 and 8 with 3 shared, so |A ∪ B| = 10; count subsets of size 0, 1, 2.

``check`` builds sets of every size and lists the small subsets."""
from itertools import combinations
from math import comb

PARAMS = {'diff': 7, 'prod': 40}
ANSWER = 56
VARIANTS = [{'diff': 3}, {'diff': 6}]


def solve(diff=7, prod=40):
    for a in range(1, prod + 1):
        if prod % a == 0:
            b, twice = prod // a, a + prod // a - diff
            if twice % 2 == 0 and 0 <= twice <= 2 * min(a, b):
                n = (a + b + diff) // 2
                return 1 + n + comb(n, 2)


def check(diff=7, prod=40):
    answers = set()
    for a in range(1, prod + 1):
        for start in range(a + 1):
            for b in range(1, prod + 1):
                A, B = set(range(a)), set(range(start, start + b))
                if a * b == prod and len(A ^ B) == diff and start + b >= a:
                    answers.add(sum(1 for k in (0, 1, 2) for _ in combinations(A | B, k)))
    assert len(answers) == 1
    return answers.pop()

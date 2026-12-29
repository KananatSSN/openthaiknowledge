"""ข้อ 9 — the counts are 3, 4, 8 and 32; B − C = {2, 4, 8, 10, 14}.

``check`` lists the subsets."""
from itertools import combinations

PARAMS = {'said': (2, 2, 16, 32)}
ANSWER = '4'
VARIANTS = [{'said': (3, 2, 16, 64)}, {'said': (2, 2, 8, 16)}]


def solve(said=(2, 2, 16, 32)):
    A, B, C = set(range(1, 7)), set(range(2, 15, 2)), set(range(3, 16, 3))
    right = (len((A | B) & C), len(A & (B | C)), 2 ** len(A - B), 2 ** len(B - C))
    return ', '.join(str(i) for i, (r, s) in enumerate(zip(right, said), 1) if r == s)


def check(said=(2, 2, 16, 32)):
    A, B, C = [1, 2, 3, 4, 5, 6], [2, 4, 6, 8, 10, 12, 14], [3, 6, 9, 12, 15]

    def subsets(s):
        return sum(1 for k in range(len(s) + 1) for _ in combinations(s, k))
    right = (sum(c in A or c in B for c in C), sum(a in B or a in C for a in A),
             subsets([a for a in A if a not in B]), subsets([b for b in B if b not in C]))
    return ', '.join(str(i) for i, (r, s) in enumerate(zip(right, said), 1) if r == s)

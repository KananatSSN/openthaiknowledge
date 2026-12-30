"""ข้อ 23 — The boys are the lightest ones. The equal pair of a boy and a girl is 47, 47 (after 44, 44 two boys could not weigh the same): 6 boys.

``check`` tries all choices of boys; w holds the weights."""
from itertools import combinations

PARAMS = {'w': (43, 44, 44, 45, 46, 47, 47, 48, 49)}
ANSWER = 6
VARIANTS = [{'w': (43, 43, 44, 44, 45, 46, 47, 48, 49)}]


def solve(w=(43, 44, 44, 45, 46, 47, 47, 48, 49)):
    found = [k for k in range(1, len(w)) if w[k - 1] == w[k] and len(set(w[:k])) == k - 1]
    return found[0] if len(found) == 1 else None


def check(w=(43, 44, 44, 45, 46, 47, 47, 48, 49)):
    found = set()
    for k in range(1, len(w)):
        for boys in combinations(range(len(w)), k):
            b = [w[i] for i in boys]
            g = [w[i] for i in range(len(w)) if i not in boys]
            if max(b) == min(g) and len(b) - len(set(b)) == 1:
                found.add(k)
    return found.pop() if len(found) == 1 else None


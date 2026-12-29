"""ข้อ 4 — A ∪ B = {3, 5, 6, 7} and C = {1, 4, 7}, so the difference is {3, 5, 6}.

The answer is the sorted tuple. ``check`` tests numbers one by one."""

PARAMS = {'A': (5, 6, 7), 'top': 8, 'c': 2}
ANSWER = (3, 5, 6)
VARIANTS = [{'A': (1, 2, 7)}, {'top': 12}, {'c': 0}]


def solve(A=(5, 6, 7), top=8, c=2):
    B = set(range(3, top, 2))
    C = {3 * n - c for n in (1, 2, 3)}
    return tuple(sorted((set(A) | B) - C))


def check(A=(5, 6, 7), top=8, c=2):
    return tuple(x for x in range(-20, 50)
                 if (x in A or (x % 2 == 1 and 2 < x < top)) and x + c not in (3, 6, 9))

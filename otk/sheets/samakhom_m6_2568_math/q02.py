"""ข้อ 2 — A − B = {1, 4, 6, 10}; 2 + 2, 4 + 2, 1 + 5 and 5 + 5 are in it, so the domain is {1, 2, 4, 5}: 12.

``A`` and ``B`` are the sets. ``solve`` starts from the sums; ``check`` tests each pair."""
PARAMS = {'A': (1, 2, 4, 5, 6, 10), 'B': (2, 5, 7)}
ANSWER = 12
VARIANTS = [{'B': (1, 3)}, {'A': (1, 2, 3, 4, 5, 6, 7, 8)}, {'A': (3, 6, 9, 12), 'B': (3, 4)}]


def solve(A, B):
    return sum({t - y for t in set(A) - set(B) for y in B} & set(A))


def check(A, B):
    return sum(x for x in A if any(x + y in A and x + y not in B for y in B))

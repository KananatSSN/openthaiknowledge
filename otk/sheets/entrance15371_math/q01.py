"""ข้อ 1 — A − B = {1, 2, 3, 4, 5} and B − A holds the two sets.

``check`` builds both sets up to a limit."""
PARAMS = {'sets': ((1, 2), (3, 4, 5))}
ANSWER = 7
VARIANTS = [{'sets': ((1, 2, 3), (4, 5, 6))}, {'sets': ((1,), (2,), (3, 4))}]


def solve(sets=((1, 2), (3, 4, 5))):
    return sum(map(len, sets)) + len(sets)


def check(sets=((1, 2), (3, 4, 5))):
    top = max(map(max, sets))
    A = set(range(1, 100))
    B = {frozenset(s) for s in sets} | set(range(top + 1, 100))
    return len(A ^ B)

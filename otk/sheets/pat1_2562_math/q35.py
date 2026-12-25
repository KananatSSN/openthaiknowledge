"""ข้อ 35 — A = U − {3, 5, 6, 7} has 6 members; B is {1, 9} with 3 and 5, so 4 members, and A × B has 24.

``both`` = A ∩ B, ``one`` = (A − B) ∪ (B − A), ``rest`` = U − A. ``check`` tries all 1024 subsets as B."""
PARAMS = {'n': 10, 'both': (1, 9), 'one': (2, 3, 4, 5, 8, 10), 'rest': (3, 5, 6, 7)}
ANSWER = 24
VARIANTS = [{'rest': (2, 5, 6, 7)}, {'one': (2, 4, 6, 8, 10), 'rest': (3, 5, 6, 7)}, {'both': (1,), 'one': (2, 9, 3), 'rest': (3, 4, 5, 6, 7, 8, 10)}]


def solve(n, both, one, rest):
    U = set(range(1, n + 1))
    A = U - set(rest)
    B = set(both) | (set(one) - A)
    return len(A) * len(B) if A & B == set(both) and A ^ B == set(one) else None


def check(n, both, one, rest):
    A = {x for x in range(1, n + 1) if x not in rest}
    found = []
    for mask in range(2 ** n):
        B = {i + 1 for i in range(n) if mask >> i & 1}
        if {x for x in A if x in B} == set(both) and {x for x in range(1, n + 1) if (x in A) != (x in B)} == set(one):
            found.append(sum(1 for _ in A for _ in B))
    return found[0] if len(found) == 1 else None

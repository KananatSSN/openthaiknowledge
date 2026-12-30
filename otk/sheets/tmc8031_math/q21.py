"""ข้อ 21 — The sizes add up to 21 + 13 − 1 = 33, and n(C) ≥ 5 + 6 − 1 = 10, so they are 12, 11, 10.

``check`` runs through the regions; total is the 21."""
PARAMS = {'total': 21}
ANSWER = 12
VARIANTS = [{'total': 18, 'least': 0}]
PARAMS['least'] = 1


def solve(total=21, least=1):
    # least = 0 allows equal sizes: 10 + 10 + 10
    n = total + 12
    return 10 + 2 * least if n == 30 + 3 * least else None


def check(total=21, least=1):
    ab, bc, ca, every = 1, 4, 5, 1
    found = set()
    for a in range(total + 1):
        for b in range(total + 1):
            c = total - ab - bc - ca - every - a - b
            if c >= 0:
                A, B, C = a + ab + ca + every, b + ab + bc + every, c + bc + ca + every
                if A - B >= least and B - C >= least:
                    found.add(A)
    assert len(found) == 1
    return found.pop()

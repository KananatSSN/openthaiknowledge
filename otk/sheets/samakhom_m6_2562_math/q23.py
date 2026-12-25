"""ข้อ 23 — with [X, Y] = XY − YX, Jacobi's identity gives (1 + αβ)A + (α − 1)B − (1 + β)C = 0, so α = 1 and β = −1.

``p`` = 1 is the number before A in AB − BA. The answer is (α, β). ``check`` tries whole numbers in the identity."""
PARAMS = {'p': 1}
ANSWER = (1, -1)
VARIANTS = [{'p': 2}, {'p': 3}, {'p': -4}]


def solve(p):
    return 1, -p


def check(p):
    out = []
    for al in range(-8, 9):
        for be in range(-8, 9):
            table = {(0, 1): (p, 1, 0), (0, 2): (al, 0, 1), (1, 2): (0, 1, be)}

            def bracket(x, y):
                v = [0, 0, 0]
                for (i, j), t in table.items():
                    k = x[i] * y[j] - x[j] * y[i]
                    v = [a + k * b for a, b in zip(v, t)]
                return v
            A, B, C = (1, 0, 0), (0, 1, 0), (0, 0, 1)
            parts = bracket(A, bracket(B, C)), bracket(B, bracket(C, A)), bracket(C, bracket(A, B))
            if all(sum(s) == 0 for s in zip(*parts)):
                out.append((al, be))
    return out[0] if len(out) == 1 else None

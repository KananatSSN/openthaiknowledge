"""ข้อ 121 — det(adj A) = (det A)ⁿ⁻¹ gives (1), and applying it twice gives (2): both hold.

``check`` computes adjugates of 3 × 3 and 4 × 4 matrices; e is the power of n − 1 in (2)."""
PARAMS = {'e': 2}
ANSWER = '1, 2'
VARIANTS = [{'e': 1}]


def solve(e=2):
    return '1, 2' if e == 2 else '1'


def check(e=2):
    def det(M):
        if len(M) == 1:
            return M[0][0]
        return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)))

    def adj(M):
        n = len(M)
        return [[(-1) ** (i + j) * det([r[:i] + r[i + 1:] for k, r in enumerate(M) if k != j]) for j in range(n)]
                for i in range(n)]
    samples = ([[1, 2, 0], [0, 1, 3], [2, 0, 1]], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[2, 0, 1], [1, 1, 0], [0, 3, 1]],
               [[1, 1, 1], [2, 2, 2], [3, 3, 3]], [[1, 0, 2, 0], [0, 3, 0, 1], [1, 1, 0, 0], [0, 0, 1, 2]])
    one = all(det(adj(M)) == 0 for M in samples if det(M) == 0)
    two = all(det(adj(adj(M))) == det(M) ** ((len(M) - 1) ** e) for M in samples)
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)

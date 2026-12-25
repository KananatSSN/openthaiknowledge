"""ข้อ 9 — by induction a ⊗ b = b for every a, so A = 5 + 9 = 14, B = 9, C = 2 and C < B < A.

``ends`` holds the 5, 9 and 2. The answer is (A, B, C). ``check`` runs the two rules as a recursion."""
PARAMS = {'ends': (5, 9, 2)}
ANSWER = (14, 9, 2)
VARIANTS = [{'ends': (3, 4, 6)}, {'ends': (1, 7, 7)}, {'ends': (6, 2, 5)}]


def solve(ends):
    return ends[0] + ends[1], ends[1], ends[2]


def check(ends):
    def op(a, b):
        return b if a == 1 else op(a - 1, op(a - 1, b))
    p, q, r = ends
    return op(2, p) + op(p, q), op(2, op(p, op(p, q))), op(op(op(q, p), p), r)

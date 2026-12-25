"""ข้อ 9 — AB⃗ = (4, 4) and DC⃗ = (6, 6): parallel, lengths 4√2 + 6√2. The line CD is x − y − 5 = 0, 9/√2 = 9√2/2 from A and from B, so choice 4
(9/2) is wrong.

``A`` is the first point. The answer lists the wrong choices. ``check`` finds the distances by areas."""
import math

PARAMS = {'A': (-3, 1)}
ANSWER = (4,)
VARIANTS = [{'A': (-2, 2)}, {'A': (0, 0)}, {'A': (6, -8)}]
B, C, D = (1, 5), (8, 3), (2, -3)


def solve(A):
    far = lambda P: abs(P[0] - P[1] - 5) / math.sqrt(2)
    near = lambda u, v: abs(u - v) < 1e-9
    right = (B[0] - A[0] == B[1] - A[1], near(math.dist(A, B) + math.dist(C, D), 10 * math.sqrt(2)),
             near(far(A), 9 * math.sqrt(2) / 2), near(far(B), 4.5))
    return tuple(i for i, r in enumerate(right, 1) if not r)


def check(A):
    def height(P):                                        # Heron, on the base CD
        a, b, c = math.dist(C, D), math.dist(P, C), math.dist(P, D)
        s = (a + b + c) / 2
        return 2 * math.sqrt(max(0, s * (s - a) * (s - b) * (s - c))) / a
    turn = math.atan2(B[1] - A[1], B[0] - A[0]) - math.atan2(C[1] - D[1], C[0] - D[0])
    right = (abs(math.sin(turn)) < 1e-9, abs((math.dist(A, B) + math.dist(C, D)) ** 2 - 200) < 1e-7,
             abs(height(A) ** 2 - 40.5) < 1e-6, abs(height(B) ** 2 - 20.25) < 1e-6)
    return tuple(i for i, r in enumerate(right, 1) if not r)

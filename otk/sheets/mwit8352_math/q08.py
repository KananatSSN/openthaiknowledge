"""ข้อ 8 — X = abc4 and Y = 5X with Y's units digit = X's tens digit and Y's tens digit = X's hundreds digit: 5X ends in 0, so c = 0; then
Y's tens digit is 2, so b = 2; Y has four digits only for a = 1: X = 1204, digit sum 7.

The answer is X's digit sum. ``solve`` runs over the digits a, b, c; ``check`` over every four-digit X.
"""

PARAMS = {"u": 4, "k": 5}
ANSWER = 7
VARIANTS = [{"u": 2}, {"u": 6}, {"k": 3, "u": 5}]


def _ok(X, k):
    Y = k * X
    return 1000 <= Y <= 9999 and Y % 10 == (X // 10) % 10 and (Y // 10) % 10 == (X // 100) % 10


def solve(u=4, k=5):
    hits = [a + b + c + u for a in range(1, 10) for b in range(10) for c in range(10) if _ok(1000 * a + 100 * b + 10 * c + u, k)]
    return hits[0] if len(hits) == 1 else None


def check(u=4, k=5):
    hits = [sum(map(int, str(X))) for X in range(1000, 10000) if X % 10 == u and _ok(X, k)]
    return hits[0] if len(hits) == 1 else None

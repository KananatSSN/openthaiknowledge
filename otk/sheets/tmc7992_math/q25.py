"""ข้อ 25 — Xₙ starts at (n² − 1)/n and has n terms with step 1: the sum is n² − 1 + n(n − 1)/2 = 589.

``check`` compares the first sets with the printed ones and adds the terms; n is the index."""
from fractions import Fraction

PARAMS = {'n': 20}
ANSWER = 589
VARIANTS = [{'n': 10}]


def solve(n=20):
    return n * n - 1 + n * (n - 1) // 2


def check(n=20):
    def X(k):
        return [Fraction(k * k - 1 + j * k, k) for j in range(k)]
    F = Fraction
    assert [X(1), X(2), X(3), X(4)] == [[0], [F(3, 2), F(5, 2)], [F(8, 3), F(11, 3), F(14, 3)], [F(15, 4), F(19, 4), F(23, 4), F(27, 4)]]
    return int(sum(X(n)))

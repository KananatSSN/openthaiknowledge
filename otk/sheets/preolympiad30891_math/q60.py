"""ข้อ 60 — u² − 16 = (u − 4)(u + 4) with u = x² + 4x − 1 is (x + 5)(x − 1)(x + 3)(x + 1), so a² + b² = 34.

``check`` finds the integer zeros of the left side minus 16; ``n`` scales the answer aᵏ + bᵏ, k = n."""

PARAMS = {'n': 2}
ANSWER = 34
VARIANTS = [{'n': 1}, {'n': 3}, {'n': 4}]


def solve(n=2):
    return (-5) ** n + (-3) ** n


def check(n=2):
    zeros = [x for x in range(-50, 51) if (x * x + 4 * x - 1) ** 2 == 16]
    assert len(zeros) == 4
    return sum(x ** n for x in zeros if x not in (1, -1))

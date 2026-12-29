"""ข้อ 46 — A³ = −I, so six consecutive powers cancel; 2548 ≡ 4 leaves A + A² + A³ + A⁴ = A² − I, with sum 1.

``check`` adds all the powers."""
PARAMS = {'n': 2548}
ANSWER = 1
VARIANTS = [{'n': 2547}]
A = ((-2, 1, -1), (-4, 2, -1), (1, -1, 0))


def solve(n=2548):
    first, second, unit = -5, 4, 3
    sums = (unit, first, second, -unit, -first, -second)
    return sum(sums[k % 6] for k in range(1, n % 6 + 1))


def check(n=2548):
    P, total = [[int(i == j) for j in range(3)] for i in range(3)], 0
    for _ in range(n):
        P = [[sum(P[i][k] * A[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        total += sum(map(sum, P))
    return total

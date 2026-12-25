"""ข้อ 32 — M acts like a + bi, and z(z¹⁰ − 1)/(z² − 1) = 0 has 0 and the 10th roots of 1 other than ±1: 9.

``n`` is the number of terms, 5. ``check`` finds all roots of the polynomial together and tests the matrices."""
PARAMS = {'n': 5}
ANSWER = 9
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 4}]


def solve(n):
    return 2 * n - 1


def check(n):
    top = 2 * n - 1
    f = lambda z: sum(z ** k for k in range(1, top + 1, 2))
    Z = [complex(0.4, 0.9) ** k for k in range(top)]
    for _ in range(500):
        for i in range(top):
            d = 1
            for j in range(top):
                if j != i:
                    d *= Z[i] - Z[j]
            Z[i] -= f(Z[i]) / d
    mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    seen = set()
    for z in Z:
        M = [[z.real, -z.imag], [z.imag, z.real]]
        power, total, square = M, [[0, 0], [0, 0]], mul(M, M)
        for _ in range(n):
            total = [[total[i][j] + power[i][j] for j in (0, 1)] for i in (0, 1)]
            power = mul(power, square)
        assert max(abs(v) for row in total for v in row) < 1e-7
        seen.add((round(z.real, 6) + 0.0, round(z.imag, 6) + 0.0))
    return len(seen)

"""ข้อ 14 — a³ + b³ + c³ = e₁³ − 3e₁e₂ + 3e₃ = 1 − 3 + 6 = 4.

``check`` finds the three roots numerically."""
PARAMS = {'c': 2}
ANSWER = 4
VARIANTS = [{'c': 3}]


def solve(c=2):
    return 1 ** 3 - 3 * 1 * 1 + 3 * c


def check(c=2):
    z = [complex(0.4, 0.9) ** k for k in range(3)]
    for _ in range(300):
        for i in range(3):
            p, q = z[i] ** 3 - z[i] ** 2 + z[i] - c, 1
            for j in range(3):
                if j != i:
                    q *= z[i] - z[j]
            z[i] -= p / q
    total = sum(r ** 3 for r in z)
    assert abs(total.imag) < 1e-9
    return total.real

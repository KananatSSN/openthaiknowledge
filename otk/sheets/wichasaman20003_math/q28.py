"""ข้อ 28 — (1 + i)/(1 − i) = i, so the condition is i^(2x − 5) = i^(x − 2), i.e. x ≡ 3 (mod 4): 3, 7, …, 155, thirty-nine values.

The answer is |B| for x ∈ {1, …, N} and i^(px − q) = i^(x − r). ``check`` raises complex numbers."""

PARAMS = {'N': 155, 'p': 2, 'q': 5, 'r': 2}
ANSWER = 39
VARIANTS = [{'N': 100}, {'p': 3, 'q': 1}, {'p': 5, 'q': 0, 'r': 0, 'N': 50}]


def solve(N=155, p=2, q=5, r=2):
    return sum(1 for x in range(1, N + 1) if ((p - 1) * x - q + r) % 4 == 0)


def check(N=155, p=2, q=5, r=2):
    w = (1 + 1j) / (1 - 1j)
    return sum(1 for x in range(1, N + 1) if abs(w ** (p * x - q) - 1j ** (x - r)) < 1e-9)

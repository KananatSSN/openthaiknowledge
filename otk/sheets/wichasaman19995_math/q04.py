"""ข้อ 4 — v × i⃗ = (0, v₃, −v₂) = (0, 1, −3), and its dot product with j⃗ + k⃗ is 1 − 3 = −2.

The answer is (v × i⃗) · (j⃗ + k⃗). ``check`` takes the full cross product."""

PARAMS = {'v1': 2, 'v2': 3, 'v3': 1}
ANSWER = -2
VARIANTS = [{'v3': 5}, {'v1': -4, 'v2': 7}, {'v1': 1, 'v2': -2, 'v3': -6}]


def solve(v1=2, v2=3, v3=1):
    return v3 - v2


def check(v1=2, v2=3, v3=1):
    u, w = (v1, v2, v3), (1, 0, 0)
    cross = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
    return sum(p * q for p, q in zip(cross, (0, 1, 1)))

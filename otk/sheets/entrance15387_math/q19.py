"""ข้อ 19 — 1/(1 + w) has real part ½ for every w ≠ −1 of size 1, and z⁵ = cis 300°.

``check`` multiplies z out and divides."""
PARAMS = {'n': 5, 'k': 1}                       # 1/(k + zⁿ)
ANSWER = 0.5
VARIANTS = [{'k': 2}, {'n': 6, 'k': 3}]


def solve(n=5, k=1):
    c = {0: 1, 5: 0.5}[n % 6]                   # the cosine of 60°n
    return (k + c) / (k * k + 2 * k * c + 1)


def check(n=5, k=1):
    z, p = complex(0.5, 3 ** 0.5 / 2), 1
    for _ in range(n):
        p *= z
    return (1 / (k + p)).real

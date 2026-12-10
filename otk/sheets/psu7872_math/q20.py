"""ข้อ 20 — four divisors means p³ (8, 27) or pq (13 of them up to 50): 15.

The answer is the count. ``solve`` counts the two forms; ``check`` counts divisors."""

PARAMS = {'n': 50, 'd': 4}
ANSWER = 15
VARIANTS = [{'n': 100}, {'n': 30}, {'n': 200}]


def solve(n=50, d=4):
    ps = [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    cubes = sum(1 for p in ps if p ** 3 <= n)
    pairs = sum(1 for i, p in enumerate(ps) for q in ps[i + 1:] if p * q <= n)
    return cubes + pairs


def check(n=50, d=4):
    return sum(1 for k in range(1, n + 1) if sum(1 for j in range(1, k + 1) if k % j == 0) == d)

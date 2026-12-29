"""ข้อ 5 — the limit is 3c/8 and the sum 3/(1 + 2/3) = 9/5.

``check`` adds the series and takes a very large n."""
PARAMS = {'r': 2, 'k': 3}
ANSWER = 4.8
TOL = 1e-6
VARIANTS = [{'r': 1}, {'k': 6}]


def solve(r=2, k=3):
    return 8 / k * 3 / (1 + r / 3)


def check(r=2, k=3):
    total = sum((-r) ** (n - 1) / 3 ** (n - 2) for n in range(1, 200))
    n = 10 ** 9
    # (kcn³ − n² + cn)/(2n + 1)³ = total
    return (total * (2 * n + 1) ** 3 + n * n) / (k * n ** 3 + n)

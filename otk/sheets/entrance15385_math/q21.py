"""ข้อ 21 — the partial sums are a₁ + (aₙ₊₁ − a₁) = aₙ₊₁, which tend to the limit.

``check`` adds up the series for three sequences."""
PARAMS = {'lim': 1}
ANSWER = '3'
VARIANTS = [{'lim': 0}]


def solve(lim=1):
    return {1: '3', 0: '2'}[lim]


def check(lim=1):
    left = {1, 2, 3}
    for f in (lambda n: lim + 5 / n, lambda n: lim + (-0.5) ** n, lambda n: lim - 2 / n ** 2):
        s, N = f(1), 20000
        for n in range(1, N):
            s += f(n + 1) - f(n)
        left &= {i for i, v in enumerate((f(1), 0, 1), 1) if abs(s - v) < 1e-3}
    return ', '.join(map(str, sorted(left)))

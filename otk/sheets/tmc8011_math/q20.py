"""ข้อ 20 — a = f(100) = 2566/2023 ≈ 1.27, in [1, 2).

``check`` solves f⁻¹(a) = 100 by bisection with the inverse formula; x is the 100."""
PARAMS = {'x': 100}
ANSWER = '1 ≤ a < 2'
VARIANTS = [{'x': 0}]


def solve(x=100):
    k = (25 * x + 66) // (20 * x + 23)
    return f'{k} ≤ a < {k + 1}'


def check(x=100):
    # f⁻¹(a) = (66 − 23a)/(20a − 25) falls for a > 5/4
    lo, hi = 1.25 + 1e-12, 100.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if (66 - 23 * a) / (20 * a - 25) > x else (lo, a)
    return f'{int(lo)} ≤ a < {int(lo) + 1}'

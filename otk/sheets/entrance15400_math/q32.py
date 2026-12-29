"""ข้อ 32 — A continuous 1–1 function only rises or only falls, so f′ keeps one sign; x³ has f′(0) = 0, and f′(−1) = f′(1).

``check`` tests the statements on examples."""
PARAMS = {'strict': False}                      # statement 3 says f′ > 0 or f′ < 0 throughout
ANSWER = '3'
VARIANTS = [{'strict': True}]


def solve(strict=False):
    return '4' if strict else '3'


def check(strict=False):
    X = [k / 4 for k in range(-20, 21)]
    slopes = (lambda x: 3 * x * x, lambda x: -3 * x * x, lambda x: 2, lambda x: -1 - 5 * x ** 4, lambda x: 1 + 3 * (x - 1) ** 2)
    V = [[s(x) for x in X] for s in slopes]     # of x³, −x³, 2x, −x − x⁵ and x + (x − 1)³
    t = (all(len(set(v)) == len(v) for v in V), all(0 not in v for v in V),
         all((min(v) > 0 or max(v) < 0) if strict else (min(v) >= 0 or max(v) <= 0) for v in V))
    return ', '.join(str(i) for i, x in enumerate(t, 1) if x) or '4'

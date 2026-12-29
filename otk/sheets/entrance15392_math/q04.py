"""ข้อ 4 — f(x) = 1/(1 + x) for |x| < 1, and (1 − x²)/(1 + x) = 1 − x.

``check`` adds the series inside and outside (−1, 1)."""
PARAMS = {'sign': -1}                           # 1 + sign·x + x² + sign·x³ + …
ANSWER = '4'
VARIANTS = [{'sign': 1}]


def solve(sign=-1):
    return '4' if sign < 0 else '2'


def check(sign=-1):
    def part(x, n):
        return sum((sign * x) ** k for k in range(n))
    everywhere = abs(part(3, 60) - part(3, 61)) < 1
    X = (-0.8, -0.3, 0.2, 0.7)
    plus, minus = (all(abs((1 - x * x) * part(x, 400) - (1 + s * x)) < 1e-9 for x in X) for s in (1, -1))
    t = (everywhere and plus, not everywhere and plus, everywhere and minus, not everywhere and minus)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)

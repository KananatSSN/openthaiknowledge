"""ข้อ 7 — m + n = ½ cot θ and m − n = ½ sin θ cot θ give ก and ข; m² + n² = ⅛ cot² θ (1 + sin² θ), not ⅛ cot² θ cos² θ.

``k`` is the ¼ in m and n. ``check`` tests the printed statements at many angles."""
import math
from fractions import Fraction

PARAMS = {'k': Fraction(1, 4)}
ANSWER = 'กข'
VARIANTS = [{'k': Fraction(1, 2)}, {'k': Fraction(-1, 4)}, {'k': 1}]


def solve(k):
    # with s = sin θ: (m² − n²)² = 16k⁴s²cot⁴ θ = 16k⁴ cos² θ cot² θ, mn = k² cos² θ cot² θ
    a = 16 * k ** 4 == k ** 2
    b = k != 0
    c = False                                            # 2k²(1 + s²) grows with s but ⅛(1 − s²) falls
    return ''.join(n for n, t in zip('กขค', (a, b, c)) if t)


def check(k):
    ok = [True, True, True]
    for d in range(3, 90, 4):
        s, c = math.sin(math.radians(d)), math.cos(math.radians(d))
        m, n = k * (1 + s) * c / s, k * (1 - s) * c / s
        near = lambda x, y: abs(x - y) <= 1e-9 * max(1, abs(x), abs(y))
        for i, (x, y) in enumerate((((m * m - n * n) ** 2, m * n), (s, (m - n) / (m + n)),
                                    (m * m + n * n, (c / s) ** 2 * c * c / 8))):
            ok[i] &= near(x, y)
    return ''.join(n for n, t in zip('กขค', ok) if t)

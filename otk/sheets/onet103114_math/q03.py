"""ข้อ 3 — √(625x⁶y⁴) = 25|x|³y², and √(625|x|³y²) = 25|x||y|√|x| = 25|xy|√|x|.

The answer lists the options equal to the expression for every x and y. ``check`` puts in numbers."""
import math

PARAMS = {'a': 25, 'b': 625}
ANSWER = '25|xy|√|x|'
VARIANTS = [{'a': 625}, {'a': 1, 'b': 390625}]


def solve(a=25, b=625):
    front = math.isqrt(a * math.isqrt(b))
    assert front ** 4 == a * a * b
    return f'{front}|xy|√|x|'


def check(a=25, b=625):
    signs = [(x, y) for x in (-3.0, 2.0) for y in (-1.5, 4.0)]
    fits = []
    for k in (25, 125):
        forms = {f'{k}|xy|√|x|': lambda x, y: k * abs(x * y) * abs(x) ** 0.5,
                 f'{k}xy√|x|': lambda x, y: k * x * y * abs(x) ** 0.5,
                 f'{k}|x|y√|x|': lambda x, y: k * abs(x) * y * abs(x) ** 0.5}
        fits += [t for t, f in forms.items()
                 if all(math.isclose(f(x, y), math.sqrt(a * math.sqrt(b * x ** 6 * y ** 4))) for x, y in signs)]
    return ', '.join(fits)

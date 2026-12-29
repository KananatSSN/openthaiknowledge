"""ข้อ 11 — Each day the weight is 1.1 times that of the day before, so f(t) = 40(1.1)ᵗ.

``check`` weighs the chick for five days and picks the rule that fits."""

PARAMS = {'birth': 40, 'percent': 10}
ANSWER = 'f(t) = 40(1.1)ᵗ'
VARIANTS = [{'birth': 50}, {'percent': 20}, {'birth': 36, 'percent': 25}]


def solve(birth=40, percent=10):
    return f'f(t) = {birth}({1 + percent / 100:g})ᵗ'


def check(birth=40, percent=10):
    w, data = birth, []
    for _ in range(5):
        w += w * percent / 100
        data.append(w)
    g = percent / 100
    rules = {f'({1 + g:g})ᵗ': lambda t: birth * (1 + g) ** t, f'({g:g})ᵗ': lambda t: birth * g ** t,
             f' + {birth * g:g}t': lambda t: birth + birth * g * t, f' + {1 + g:g}t': lambda t: birth + (1 + g) * t,
             f' + {g:g}t': lambda t: birth + g * t}
    fits = [r for r, f in rules.items() if all(abs(f(t) - w) < 1e-9 for t, w in enumerate(data, 1))]
    assert len(fits) == 1
    return f'f(t) = {birth}{fits[0]}'

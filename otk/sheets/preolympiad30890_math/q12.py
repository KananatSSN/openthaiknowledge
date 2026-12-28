"""ข้อ 12 — (2ˣ·2ˣ)ˣ = (2²ˣ)ˣ = 4^(x²).

The answer is the option equal to it at the sample x. ``solve`` compares exponents of 2, ``check``
full values, at two more points as well."""

PARAMS = {'x': 3}
ANSWER = 'ค'
VARIANTS = [{'x': 5}, {'x': 4}, {'x': 1.5}]


def solve(x=3):
    exponents = {'ก': x * x, 'ข': 4 * x, 'ค': 2 * x * x, 'ง': 4 * x * x}
    return ', '.join(k for k, e in exponents.items() if e == 2 * x * x)


def check(x=3):
    forms = {'ก': lambda t: 2 ** (t * t), 'ข': lambda t: 4 ** (2 * t), 'ค': lambda t: 4 ** (t * t),
             'ง': lambda t: 16 ** (t * t)}
    return ', '.join(k for k, f in forms.items()
                     if all(abs(f(t) / (2 ** t * 2 ** t) ** t - 1) < 1e-9 for t in (x, 1, 2.5)))

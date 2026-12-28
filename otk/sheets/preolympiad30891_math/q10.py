"""ข้อ 10 — A common divisor is at most min(a, b), so a + b + 1 is impossible; a, b and |a − b| all occur.

The last option is a + b + c. ``check`` looks for a pair with each value as its HCF."""
import math

PARAMS = {'c': 1}
ANSWER = 'ง'
VARIANTS = [{'c': 2}, {'c': 0}, {'c': 7}]


def solve(c=1):
    examples = {'ก': (2, 4, 2), 'ข': (4, 2, 2), 'ค': (2, 4, 2)}
    assert all(math.gcd(a, b) == g for a, b, g in examples.values())
    return 'ง' if c >= 0 else 'ไม่มี'               # a + b + c > min(a, b)


def check(c=1):
    pairs = [(a, b, math.gcd(a, b)) for a in range(1, 40) for b in range(1, 40)]
    forms = {'ก': lambda a, b: a, 'ข': lambda a, b: b, 'ค': lambda a, b: abs(a - b), 'ง': lambda a, b: a + b + c}
    return ', '.join(k for k, f in forms.items() if not any(f(a, b) == g for a, b, g in pairs)) or 'ไม่มี'

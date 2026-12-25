"""ข้อ 30 — cot 45° = 1 gives cot 20° cot 25° − 1 = cot 20° + cot 25°, so the product (1 − cot 20°)(1 − cot 25°) is 2.

The angles are ``a`` and ``b``. ``check`` multiplies the values."""
import math

PARAMS = {'a': 20, 'b': 25}
ANSWER = 2
VARIANTS = [{'a': 30, 'b': 60}, {'b': 40}, {'a': 50, 'b': 10}]


def solve(a, b):
    s, t = math.radians(a), math.radians(b)
    together = math.sin(s + t) / (math.sin(s) * math.sin(t))      # cot a + cot b
    return 2 + (math.cos(s + t) / math.sin(s + t) - 1) * together


def check(a, b):
    cot = lambda d: 1 / math.tan(math.radians(d))
    return (1 - cot(a)) * (1 - cot(b))

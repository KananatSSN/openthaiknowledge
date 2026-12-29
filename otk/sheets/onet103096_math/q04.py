"""ข้อ 4 — b/a = 3²/2³ = 9/8 and c/a = 2³/3² = 8/9, so c < a < b.

The powers of 2 and 3 in b and c are the parameters. ``check`` multiplies out."""
import math

PARAMS = {'b': (9, 14), 'c': (15, 10)}
ANSWER = 'c < a < b'
VARIANTS = [{'b': (8, 14)}, {'c': (16, 10)}, {'b': (10, 14), 'c': (13, 11)}]


def solve(b=(9, 14), c=(15, 10)):
    logs = {k: p * math.log(2) + q * math.log(3) for k, (p, q) in {'a': (12, 12), 'b': b, 'c': c}.items()}
    return ' < '.join(sorted(logs, key=logs.get))


def check(b=(9, 14), c=(15, 10)):
    value = {'a': 6 ** 12, 'b': 2 ** b[0] * 3 ** b[1], 'c': 2 ** c[0] * 3 ** c[1]}
    assert len(set(value.values())) == 3
    return ' < '.join(k for k, _ in sorted(value.items(), key=lambda kv: kv[1]))

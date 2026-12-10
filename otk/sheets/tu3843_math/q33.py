"""ข้อ 33 — (89⁴² + 247)/(89⁴⁰ − 24) = 89² + (247 + 24·89²)/(89⁴⁰ − 24), and the remainder fraction is below 1: a = 7921 and 2a − 7 = 15835.

The answer is 2a − 7. ``check`` divides the big integers."""

PARAMS = {'b': 89, 'e': 40, 'p': 247, 'q': 24}
ANSWER = 15835
VARIANTS = [{'b': 7}, {'e': 10}, {'b': 11, 'p': 5, 'q': 3}]


def solve(b=89, e=40, p=247, q=24):
    a = b * b
    assert p + q * b * b < b ** e - q
    return 2 * a - 7


def check(b=89, e=40, p=247, q=24):
    a = (b ** (e + 2) + p) // (b ** e - q)
    return 2 * a - 7

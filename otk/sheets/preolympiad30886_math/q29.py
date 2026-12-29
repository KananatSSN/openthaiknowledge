"""ข้อ 29 — x/4 = 87, so x = 348.

A quarter of x exceeds ``a`` by ``b``. ``check`` counts up."""

PARAMS = {'a': 67, 'b': 20}
ANSWER = 348
VARIANTS = [{'a': 30}, {'b': 5}, {'a': 11, 'b': 9}]


def solve(a=67, b=20):
    return 4 * (a + b)


def check(a=67, b=20):
    return next(x for x in range(0, 2000) if x - 4 * a == 4 * b)

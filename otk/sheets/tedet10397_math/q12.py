"""ข้อ 12 — Remainder 59.

``check`` compares all remainders; a and b are the limits."""
PARAMS = {'a': 250, 'b': 325}
ANSWER = 299
VARIANTS = [{'a': 200, 'b': 270}]


def solve(a=250, b=325):
    return max(range(a + 1, b), key=lambda n: n % 60)


def check(a=250, b=325):
    n = 59
    while n <= a:
        n += 60
    return n if n < b else None


"""ข้อ 5 — 81³ × 243² = 3¹² × 3¹⁰ = 3²².

The answer is the power of 3. ``check`` divides by 3 again and again."""

PARAMS = {'a': (81, 3), 'b': (243, 2)}
ANSWER = 22
VARIANTS = [{'a': (27, 4)}, {'b': (9, 5)}, {'a': (729, 2), 'b': (3, 7)}]


def solve(a=(81, 3), b=(243, 2)):
    power = {3 ** k: k for k in range(1, 12)}
    return power[a[0]] * a[1] + power[b[0]] * b[1]


def check(a=(81, 3), b=(243, 2)):
    n, k = a[0] ** a[1] * b[0] ** b[1], 0
    while n > 1:
        n, rest = divmod(n, 3)
        assert rest == 0
        k += 1
    return k

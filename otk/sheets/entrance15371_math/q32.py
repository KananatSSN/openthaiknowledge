"""ข้อ 32 — (f ∘ f)(n²) = n² − 2, so 9,455 − 285 − 42.

``check`` adds the 21 terms."""
PARAMS = {'a': 10, 'b': 30}
ANSWER = 9128
VARIANTS = [{'b': 20}, {'a': 1}]


def solve(a=10, b=30):
    def squares(n):
        return n * (n + 1) * (2 * n + 1) // 6
    return squares(b) - squares(a - 1) - 2 * (b - a + 1)


def check(a=10, b=30):
    def f(x):
        return x - 1
    return sum(f(f(n * n)) for n in range(a, b + 1))

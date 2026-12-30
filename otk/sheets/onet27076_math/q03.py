"""ข้อ 3 — x² + 2ax + a² + x² − b². The answer is the option number.

``check`` puts numbers in; s is the sign in the second bracket (−1)."""
PARAMS = {'s': -1}
ANSWER = 3
VARIANTS = [{'s': 1}]


def solve(s=-1):
    # (x + s·b)(x + b): the middle term b(1 + s)x is lost only for s = −1
    return 3 if s == -1 else None


def check(s=-1):
    def f(x, a, b):
        return (x + a) ** 2 + (x + s * b) * (x + b)
    options = (lambda x, a, b: 2 * x * x + a * a - b * b, lambda x, a, b: 2 * x * x - 2 * b * x + a * a - b * b,
               lambda x, a, b: 2 * x * x + 2 * a * x + a * a - b * b, lambda x, a, b: 2 * x * x + 2 * a * x - 2 * b * x + a * a - b * b)
    return next((k for k, g in enumerate(options, 1) if all(f(x, a, b) == g(x, a, b) for x in range(4) for a in range(1, 4) for b in range(1, 4))), None)


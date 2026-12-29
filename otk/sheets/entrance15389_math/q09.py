"""ข้อ 9 — p = 9 − 3m = 3(3 − m) is prime only for m = 2; then n = −2.

``check`` tries whole m and n."""
PARAMS = {'rem': 4}
ANSWER = '2, -2'                                # m, n
VARIANTS = [{'rem': 8}, {'rem': 0}]


def solve(rem=4):
    q = rem // 4
    return f'{1 + q}, {3 * q - 5}'


def check(rem=4):
    def f(x, m, n, p):
        return x ** 3 + m * x * x + n * x + p
    for p in (p for p in range(2, 60) if all(p % d for d in range(2, p))):
        for m in range(-40, 41):
            for n in range(-40, 41):
                if f(-3, m, n, p) == 0 and f(1, m, n, p) == rem:
                    return f'{m}, {n}'

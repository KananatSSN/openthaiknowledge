"""ข้อ 14 — 76 = 4 · 19.

``check`` tries every one-digit divisor and compares the written lines; n is the dividend and t the tens of the last product."""
PARAMS = {'n': 78, 't': 3}
ANSWER = 1
VARIANTS = [{'n': 89, 't': 2}]


def solve(n=78, t=3):
    for d in range(1, 10):
        if 9 * d // 10 == t and (n - 2) % d == 0 and (n - 2) // d % 10 == 9:
            return (n - 2) // d // 10
    return None


def check(n=78, t=3):
    fit = set()
    for d in range(1, 10):
        a, left = divmod(n // 10, d)
        line = 10 * left + n % 10
        if 10 * t <= 9 * d < 10 * t + 10 and line - 9 * d == 2:
            fit.add(a)
    return fit.pop() if len(fit) == 1 else None


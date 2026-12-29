"""ข้อ 29 — a + b = 6 makes a = 8, b = −2, so c = −16 and f′(−16) = −38.

``check`` tries whole roots."""
PARAMS = {'total': 20}
ANSWER = -38
VARIANTS = [{'total': 15}, {'total': 16}]


def solve(total=20):
    a = total - 12
    return 2 * a * (6 - a) - 6


def check(total=20):
    a, b = next((a, b) for a in range(-50, 51) for b in range(-50, 51) if a + b == 6 and 3 * a + 2 * b == total)
    c = a * b

    def f(x):
        return x * x - 6 * x + c
    return (f(c + 1) - f(c - 1)) / 2

"""ข้อ 1 — 10 take both, so 40 − 10 take one only.

``check`` tries the number taking both."""
PARAMS = {'n': 40, 'f': 30, 'g': 20}
ANSWER = 30
VARIANTS = [{'f': 25}, {'n': 45}]


def solve(n=40, f=30, g=20):
    return 2 * n - f - g


def check(n=40, f=30, g=20):
    x = next(x for x in range(min(f, g) + 1) if (f - x) + (g - x) + x == n)
    return (f - x) + (g - x)

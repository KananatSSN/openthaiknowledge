"""ข้อ 12 — 519.5 + 10(50 − 35)/40 = 523.25.

``check`` spreads the marks over their classes."""
PARAMS = {'f': (15, 20, 40, 15, 10)}
ANSWER = 523.25
VARIANTS = [{'f': (15, 30, 20, 25, 10)}]


def solve(f=(15, 20, 40, 15, 10)):
    half, low, k = sum(f) / 2, 0, 0
    while low + f[k] < half:
        low += f[k]
        k += 1
    return 499.5 + 10 * k + 10 * (half - low) / f[k]


def check(f=(15, 20, 40, 15, 10)):
    x = [499.5 + 10 * k + 10 * (j + 1) / n for k, n in enumerate(f) for j in range(n)]
    return x[sum(f) // 2 - 1]

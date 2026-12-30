"""ข้อ 3 — N = 4 · 1523548331041 = 6094193324164 with the digit sum 52.

``check`` multiplies digit by digit; n is the 2468642."""
PARAMS = {'n': 2468642}
ANSWER = 52
VARIANTS = [{'n': 1234321}]


def solve(n=2468642):
    k = n // 1234321
    return sum(map(int, str(k * k * 1523548331041)))


def check(n=2468642):
    d = [int(c) for c in reversed(str(n))]
    out = [0] * (2 * len(d) + 1)
    for i, a in enumerate(d):
        for j, b in enumerate(d):
            out[i + j] += a * b
    for i in range(len(out) - 1):
        out[i + 1] += out[i] // 10
        out[i] %= 10
    return sum(out)

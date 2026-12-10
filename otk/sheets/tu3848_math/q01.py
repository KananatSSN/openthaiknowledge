"""ข้อ 1 — f(n) = n − f(n − 1) with f(1) = 1 gives f(n) = ⌈n/2⌉: f(221) = 111.

The answer is the value. ``check`` unwinds the brackets."""

PARAMS = {'n': 221}
ANSWER = 111
VARIANTS = [{'n': 100}, {'n': 51}, {'n': 1000}]


def solve(n=221):
    return (n + 1) // 2


def check(n=221):
    v = 1
    for k in range(2, n + 1):
        v = k - v
    return v

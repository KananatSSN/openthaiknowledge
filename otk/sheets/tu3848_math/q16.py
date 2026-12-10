"""ข้อ 16 — 112 = 111 + 1, so the bracket is (111²²² − 1)/110 and the whole is 111²²²: b − a = 111.

The answer is b − a with a ≤ 1000. ``check`` builds the big number and divides out each base."""

PARAMS = {'base': 111, 'top': 221}
ANSWER = 111
VARIANTS = [{'base': 11, 'top': 30}, {'base': 7, 'top': 12}, {'base': 999, 'top': 3}]
NOTE = 'The smallest base that works is taken (a = 111 is not itself a power).'


def solve(base=111, top=221):
    return (top + 1) - base


def check(base=111, top=221):
    N = (base - 1) * (sum(base ** k for k in range(2, top + 1)) + base + 1) + 1
    for a in range(2, 1001):
        n, b = N, 0
        while n % a == 0:
            n //= a
            b += 1
        if n == 1:
            best = (a, b)
            break
    return best[1] - best[0]

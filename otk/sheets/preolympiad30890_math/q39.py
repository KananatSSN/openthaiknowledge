"""ข้อ 39 — 50x² + 50·51x = 0 gives x = 0 or −51, so the sum of absolute values is 51.

There are ``n`` squares. ``check`` scans the integers."""

PARAMS = {'n': 50}
ANSWER = 51
VARIANTS = [{'n': 10}, {'n': 23}, {'n': 80}]


def solve(n=50):
    return n + 1


def check(n=50):
    left = sum(k * k for k in range(1, n + 1))
    return sum(abs(x) for x in range(-120, 121) if sum((x + k) ** 2 for k in range(1, n + 1)) == left)

"""ข้อ 4 — (x − 2)² ≤ 1 holds on the whole interval [1, 3]: infinitely many numbers.

``check`` counts allowed values on two nets, one finer than the other; c is the 1 under the root."""
PARAMS = {'c': 1}
ANSWER = 'อนันต์'
VARIANTS = [{'c': 0}]


def solve(c=1):
    return 'อนันต์' if c > 0 else 1 if c == 0 else 0


def check(c=1):
    counts = [sum(c * n * n - (k - 2 * n) ** 2 >= 0 for k in range(-10 * n, 10 * n + 1)) for n in (8, 64)]
    return counts[0] if counts[0] == counts[1] else 'อนันต์'

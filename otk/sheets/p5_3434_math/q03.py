"""ข้อ 3 — 110 pencils: 9 dozen (486 baht) and 2 singles (10 baht) cost 496 baht, the cheapest mix (option 3).

The answer is the least cost of n pencils at p each or q a dozen. ``check`` tries every number of dozens, including buying more than n."""

PARAMS = {'n': 110, 'p': 5, 'q': 54}
ANSWER = 496
VARIANTS = [{'n': 100}, {'q': 50}, {'n': 47, 'p': 6, 'q': 60}]


def solve(n=110, p=5, q=54):
    d, r = divmod(n, 12)
    return d * q + min(r * p, q)


def check(n=110, p=5, q=54):
    return min(k * q + max(0, n - 12 * k) * p for k in range(n // 12 + 2))

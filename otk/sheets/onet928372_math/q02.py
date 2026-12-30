"""ข้อ 2 — 71586 is more than half of 100000, so 200000.

``check`` compares the distances to the two neighbours; n is the area."""
PARAMS = {'n': 171586}
ANSWER = 200000
VARIANTS = [{'n': 141586}]


def solve(n=171586):
    return (n + 50000) // 100000 * 100000


def check(n=171586):
    return min(range(0, 10 ** 6, 10 ** 5), key=lambda k: abs(k - n))


"""ข้อ 29 — 166 and 82.

``check`` adds the remainders in groups; n is the last number."""
PARAMS = {'n': 199}
ANSWER = 248
VARIANTS = [{'n': 189}]


def solve(n=199):
    return sum(k % 5 if k % 2 else k % 4 for k in range(35, n + 1))


def check(n=199):
    odd, even = (n - 35) // 2 + 1, (n - 35) // 2
    full, rest = divmod(odd, 5)
    return 10 * full + sum((0, 2, 4, 1, 3)[:rest]) + 2 * (even // 2)


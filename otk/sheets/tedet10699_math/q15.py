"""ข้อ 15 — 11 full rounds of 78 and 1 + 2 + … + 7.

``check`` adds the remainders; n is the 150."""
PARAMS = {'n': 150}
ANSWER = 886
VARIANTS = [{'n': 140}]


def solve(n=150):
    full, rest = divmod(n, 13)
    return 78 * full + rest * (rest + 1) // 2


def check(n=150):
    return sum(a % 13 for a in range(144, 144 + n))


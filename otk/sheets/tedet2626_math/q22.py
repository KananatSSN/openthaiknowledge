"""ข้อ 22 — 100 zeros in each of three places, and three in 3,000.

``check`` writes the numbers down; b is the 3,000."""
PARAMS = {'b': 3000}
ANSWER = 303
VARIANTS = [{'b': 2100}]


def solve(b=3000):
    # zeros at each place of the numbers 2,000 to b − 1, then those of b
    n = b - 2000
    return n // 10 + (n // 100) * 10 + (n // 1000) * 100 + (100 if n % 1000 else 0) + str(b).count('0')


def check(b=3000):
    return ''.join(map(str, range(2000, b + 1))).count('0')


"""ข้อ 10 — One digit from each of {1, 7}, {3, 9} and {5}: 4 sets with 6 orders, 24.

``check`` tests all numbers; repeats = True allows equal digits."""
PARAMS = {'repeats': False}
ANSWER = 24
VARIANTS = [{'repeats': True}]


def solve(repeats=False):
    # equal remainders: 1, 7 → 2³; 3, 9 → 2³; 5 → 1
    return 24 + (17 if repeats else 0)


def check(repeats=False):
    return sum(n % 3 == 0 and all(int(c) % 2 for c in str(n)) and (repeats or len(set(str(n))) == 3) for n in range(100, 1000))

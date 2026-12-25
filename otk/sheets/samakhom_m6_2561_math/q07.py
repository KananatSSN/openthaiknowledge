"""ข้อ 7 — the remainders by 4 repeat every 6: 0, 1, 1, 2, 3, 1; 2018 leaves 2, so the remainder is 1.

``n`` is the 2018 and ``m`` the 4. ``check`` works the number out."""
PARAMS = {'n': 2018, 'm': 4}
ANSWER = 1
VARIANTS = [{'n': 2020}, {'n': 100, 'm': 7}, {'n': 999, 'm': 10}]


def solve(n, m):
    seen = [0, 1 % m]
    while len(seen) < 3 or seen[-2:] != [0, 1 % m]:
        seen.append((seen[-1] + seen[-2]) % m)
    return seen[n % (len(seen) - 2)]


def check(n, m):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a % m

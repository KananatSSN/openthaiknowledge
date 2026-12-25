"""ข้อ 42 — x − y = 99(a − c) is largest for a = 9, c = 1, and b runs over 2 to 8: 7·901 + 10·35 = 6657.

The digits are 1 to ``n``. ``check`` lists the numbers."""
PARAMS = {'n': 9}
ANSWER = 6657
VARIANTS = [{'n': 5}, {'n': 3}, {'n': 8}]


def solve(n):
    return (n - 2) * (100 * n + 1) + 10 * sum(range(2, n))


def check(n):
    xs = [x for x in range(100, 1000) if len(set(str(x))) == 3 and all(1 <= int(d) <= n for d in str(x))]
    gap = lambda x: x - int(str(x)[::-1])
    best = max(map(gap, xs))
    return sum(x for x in xs if gap(x) == best)

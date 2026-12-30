"""ข้อ 28 — Only the sizes count: 10 is a sum of three positive numbers in 8 ways.

``check`` lists the sizes in order; n is the 10."""
PARAMS = {'n': 10}
ANSWER = 8
VARIANTS = [{'n': 12}]


def solve(n=10):
    return (n * n + 6) // 12


def check(n=10):
    return sum(a <= b <= n - a - b for a in range(1, n) for b in range(a, n))


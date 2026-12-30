"""ข้อ 21 — aaaa = a · 11 · 101 has 4 times as many divisors as a; 8 has four (9 only three), so N = 8888 and S(8890) = 25.

``check`` counts the divisors; count is the 16."""
PARAMS = {'count': 16}
ANSWER = 25
VARIANTS = [{'count': 12}]


def solve(count=16):
    a = max(a for a in range(1, 10) if 4 * sum(a % d == 0 for d in range(1, a + 1)) == count)
    return sum(map(int, str(1111 * a + 2)))


def check(count=16):
    for n in range(9999, 1110, -1111):
        if sum(n % d == 0 for d in range(1, n + 1)) == count:
            return sum(map(int, str(n + 2)))


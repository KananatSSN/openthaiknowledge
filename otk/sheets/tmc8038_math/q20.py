"""ข้อ 20 — 2554 = 2 · 1277 with 1277 prime: 1 · 1 · 2554 and 1 · 2 · 1277, two sums.

``check`` tries all products; n is the 2554."""
PARAMS = {'n': 2554}
ANSWER = 2
VARIANTS = [{'n': 72}]


def solve(n=2554):
    divisors = [d for d in range(1, n + 1) if n % d == 0]
    return len({a + b + n // a // b for a in divisors for b in divisors if n // a % b == 0})


def check(n=2554):
    sums, a = set(), 1
    while a ** 3 <= n:
        b = a
        while a * b * b <= n:
            if n % (a * b) == 0:
                sums.add(a + b + n // (a * b))
            b += 1
        a += 1
    return len(sums)


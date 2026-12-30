"""ข้อ 23 — AB = 81 and CD = 64.

``check`` counts the divisors of all two-digit numbers; k is the 7 factors."""
PARAMS = {'k': 7}
ANSWER = 19
VARIANTS = [{'k': 9}]


def solve(k=7):
    count = lambda n: sum(n % d == 0 for d in range(1, n + 1))
    sums = {sum(map(int, f'{a}{b}')) for a in range(10, 100) if count(a) == 5 for b in range(10, 100) if count(b) == k and len(set(f'{a}{b}')) == 4}
    return min(sums) if len(sums) == 1 else None


def check(k=7):
    tau = [0] * 100
    for d in range(1, 100):
        for m in range(d, 100, d):
            tau[m] += 1
    ok = set()
    for n in range(1000, 10000):
        a, b = divmod(n, 100)
        D = [n // 1000, n // 100 % 10, n // 10 % 10, n % 10]
        if b > 9 and tau[a] == 5 and tau[b] == k and len(set(D)) == 4:
            ok.add(sum(D))
    return ok.pop() if len(ok) == 1 else None


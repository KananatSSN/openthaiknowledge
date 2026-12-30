"""ข้อ 21 — 74 = 2 · 37; 47 is a prime number, 7 + 4 = 11 and 4 = 2².

``check`` tests all numbers; s lists the digits of which one must appear."""
PARAMS = {'s': (0, 1, 4, 9)}
ANSWER = 74
VARIANTS = [{'s': (0, 1, 8)}]


def solve(s=(0, 1, 4, 9)):
    good = [2 * p for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)]
    good = [n for n in good if n // 10 + n % 10 * 10 in (43, 47, 83, 67, 89) and sum(divmod(n, 10)) in (11, 13, 17) and set(divmod(n, 10)) & set(s)]
    return min(good)


def check(s=(0, 1, 4, 9)):
    def prime(n):
        return n > 1 and all(n % k for k in range(2, n))
    for n in range(10, 100):
        a, b = divmod(n, 10)
        if n % 2 == 0 and sum(n % d == 0 for d in range(1, n + 1)) == 4 and prime(10 * b + a) and a + b > 9 and prime(a + b) and any(x in s for x in (a, b)):
            return n
    return None


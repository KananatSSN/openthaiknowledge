"""ข้อ 14 — 7 + 17 + 43.

``check`` divides the numbers down; n is the 84."""
PARAMS = {'n': 84}
ANSWER = 67
VARIANTS = [{'n': 90}]


def solve(n=84):
    def top(m):
        p = 2
        while m > 1:
            if m % p:
                p += 1
            else:
                m //= p
        return p
    return sum(top(n + k) for k in range(3))


def check(n=84):
    prime = [p for p in range(2, n + 3) if all(p % d for d in range(2, p))]
    return sum(max(p for p in prime if m % p == 0) for m in (n, n + 1, n + 2))


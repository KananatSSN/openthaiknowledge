"""ข้อ 2 — The brackets give −(1 − 2 + 3 − … + 2553 − 2554) = 1277, a prime number.

``check`` opens the brackets from the inside; n is the 2554. The answer lists the true statements."""
PARAMS = {'n': 2554}
ANSWER = (4,)
VARIANTS = [{'n': 24}]


def facts(v):
    prime = v > 1 and all(v % d for d in range(2, int(v ** 0.5) + 1))
    return tuple(k for k, ok in enumerate((v % 2 == 0, v % 3 == 0, v % 4 == 0, prime), 1) if ok)


def solve(n=2554):
    return facts(n // 2)


def check(n=2554):
    v = n
    for k in range(n - 1, 0, -1):
        v = k - v
    return facts(-v)


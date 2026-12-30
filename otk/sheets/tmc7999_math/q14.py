"""ข้อ 14 — k! + (k + 1)! = k!(k + 2) must contain 43 and 47: k + 2 = 47 and 43 | 45!, so k = 45.

``check`` adds the factorials; m is the 2021."""
PARAMS = {'m': 2021}
ANSWER = 45
VARIANTS = [{'m': 1763}]


def solve(m=2021):
    k = 1
    while True:
        rest = m
        for f in list(range(2, k + 1)) + [k + 2]:
            for d in range(2, f + 1):
                while rest % d == 0 and f % d == 0:
                    rest, f = rest // d, f // d
        if rest == 1:
            return k
        k += 1


def check(m=2021):
    k, f = 1, 1
    while (f + f * (k + 1)) % m:
        k += 1
        f *= k
    return k


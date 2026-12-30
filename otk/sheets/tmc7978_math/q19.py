"""ข้อ 19 — 64 divides 10²⁰¹⁹ and 10²⁰²⁰, so the product leaves (−1)(−1) = 1.

``check`` builds the remainders digit by digit; the numbers of nines are the parameter."""
PARAMS = {'nines': (2019, 2020)}
ANSWER = 1
VARIANTS = [{'nines': (2, 3)}]


def solve(nines=(2019, 2020)):
    r = 1
    for n in nines:
        r = r * (-1 if n >= 6 else 10 ** n - 1) % 64
    return r


def check(nines=(2019, 2020)):
    out = 1
    for n in nines:
        r = 0
        for _ in range(n):
            r = (10 * r + 9) % 64
        out = out * r % 64
    return out


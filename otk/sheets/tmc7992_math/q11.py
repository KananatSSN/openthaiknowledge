"""ข้อ 11 — P(z) + 5 = (z + 5)², so the equation is (z + 5)¹⁶ = 5 and its 16 roots add up to −80.

``check`` reads the sum from the coefficients of the polynomial; n is the number of P's."""
PARAMS = {'n': 4}
ANSWER = -80
VARIANTS = [{'n': 3}]


def solve(n=4):
    return -5 * 2 ** n


def check(n=4):
    def mul(p, q):
        out = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i + j] += a * b
        return out
    p = [1, 0]                                       # highest power first
    for _ in range(n):
        q = mul(p, p)
        for i, a in enumerate(p[::-1]):
            q[-1 - i] += 10 * a
        q[-1] += 20
        p = q
    assert p[0] == 1 and len(p) == 2 ** n + 1
    return -p[1]

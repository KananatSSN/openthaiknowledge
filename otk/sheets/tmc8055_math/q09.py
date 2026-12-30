"""ข้อ 9 — The sum of the coefficients is the value at x = 1: 1 + 3 + (−6)(−3) = 22.

``check`` multiplies the polynomials out; q is the 4 in Q(x) = x − 4."""
PARAMS = {'q': 4}
ANSWER = 22
VARIANTS = [{'q': 2}]


def solve(q=4):
    return (4 + 2 - 5) + (5 - 1 - 1) + (-2 + 1 - 5) * (1 - q)


def check(q=4):
    out = [-5 + 5, 0, 2 - 1, 4 - 1]
    for i, p in enumerate((-5, 1, -2)):
        for j, c in enumerate((-q, 1)):
            out[i + j] += p * c
    return sum(out)


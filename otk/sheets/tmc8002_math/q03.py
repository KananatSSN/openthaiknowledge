"""ข้อ 3 — AᵗB is 25 × 64, its transpose 64 × 25, and times C it is 64 × 64.

``check`` multiplies matrices of ones; the number of columns of C is the parameter."""
PARAMS = {'k': 64}
ANSWER = '64 × 64'
VARIANTS = [{'k': 25}]


def solve(k=64):
    return f'64 × {k}'


def check(k=64):
    def ones(r, c):
        return [[1] * c for _ in range(r)]

    def turn(m):
        return [list(r) for r in zip(*m)]

    def mul(p, q):
        assert len(p[0]) == len(q)
        cols = turn(q)
        return [[sum(x * y for x, y in zip(r, c)) for c in cols] for r in p]
    m = mul(turn(mul(turn(ones(20, 25)), ones(20, 64))), ones(25, k))
    return f'{len(m)} × {len(m[0])}'

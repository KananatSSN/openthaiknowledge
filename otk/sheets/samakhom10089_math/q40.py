"""ข้อ 40 — 157 − 5 = 152 and 157 − 25 = 132 are no powers of 2, 157 − 125 = 32 = 2⁵: x + y = 8, which lies in {7, 8, 10}.

``check`` searches both exponents; the answer is the sum itself, N replaces 157."""
PARAMS = {'N': 157}
ANSWER = 8
VARIANTS = [{'N': 141}]


def solve(N=157):
    sums = []
    for y in range(1, 10):
        rest = N - 5 ** y
        if rest > 1 and rest & (rest - 1) == 0:
            sums.append(rest.bit_length() - 1 + y)
    assert len(sums) == 1
    return sums[0]


def check(N=157):
    sums = {x + y for x in range(1, 12) for y in range(1, 12) if 2 ** x + 5 ** y == N}
    assert len(sums) == 1
    return sums.pop()

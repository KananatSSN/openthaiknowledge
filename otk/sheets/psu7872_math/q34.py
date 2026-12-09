"""ข้อ 34 — the fives in M come from 10⁵ and 20¹⁰ (15) and N = 500 adds 3; twos are plentiful: 18 trailing zeros.

The answer is the number of trailing zeros. ``check`` builds the number."""

PARAMS = {'top': 10, 'N': 500}
ANSWER = 18
VARIANTS = [{'top': 15}, {'N': 7}, {'top': 20, 'N': 1}]


def solve(top=10, N=500):
    def v(x, p):
        n = 0
        while x % p == 0:
            x //= p
            n += 1
        return n

    fives = sum(k * v(2 * k, 5) for k in range(1, top + 1)) + v(N, 5)
    twos = sum(k * v(2 * k, 2) for k in range(1, top + 1)) + v(N, 2)
    return min(fives, twos)


def check(top=10, N=500):
    M = 1
    for k in range(1, top + 1):
        M *= (2 * k) ** k
    s = str(M * N)
    return len(s) - len(s.rstrip("0"))

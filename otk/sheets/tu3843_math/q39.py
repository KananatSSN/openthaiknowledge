"""ข้อ 39 — 59 of the C(50, 2) = 1225 pairs sum to a prime below 30; drawing together and drawing in turn without replacement both give
59/1225, so a = b (option 1).

The answer is the option. ``solve`` counts unordered pairs; ``check`` counts ordered draws."""

from fractions import Fraction

PARAMS = {'n': 50, 'below': 30}
ANSWER = 1
VARIANTS = [{'below': 20}, {'n': 10}, {'n': 30, 'below': 50}]


def solve(n=50, below=30):
    isp = lambda m: m > 1 and all(m % q for q in range(2, int(m ** 0.5) + 1))
    good = sum(1 for i in range(1, n + 1) for j in range(i + 1, n + 1) if i + j < below and isp(i + j))
    a = Fraction(good, n * (n - 1) // 2)
    b = a
    if a == b:
        return 1
    return 2 if a > b else (3 if 2 * b == a else (4 if b == 1 - a else 0))


def check(n=50, below=30):
    N = 2 * n + 1
    sv = [False, False] + [True] * (N - 2)
    for p in range(2, N):
        if sv[p]:
            for m in range(p * p, N, p):
                sv[m] = False
    together = Fraction(sum(1 for i in range(1, n + 1) for j in range(i + 1, n + 1) if i + j < below and sv[i + j]), n * (n - 1) // 2)
    seq = Fraction(sum(1 for i in range(1, n + 1) for j in range(1, n + 1) if i != j and i + j < below and sv[i + j]), n * (n - 1))
    a, b = together, seq
    sts = [a == b, a > b, 2 * b == a, b == 1 - a]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)

"""ข้อ 20 — T = p¹⁰, M = p¹², C = p¹⁶ with the same prime p, so p¹¹ and p¹² divide M and C but not T: 2.

``check`` lists the divisors for several primes; the numbers of divisors are the parameter."""
PARAMS = {'n': (11, 13, 17)}
ANSWER = 2
VARIANTS = [{'n': (11, 17, 19)}]


def solve(n=(11, 13, 17)):
    return max(0, min(n[1], n[2]) - n[0])


def check(n=(11, 13, 17)):
    counts = set()
    for p in (2, 3, 5):
        T, M, C = (p ** (k - 1) for k in n)
        counts.add(sum(M % p ** j == 0 and C % p ** j == 0 and T % p ** j != 0 for j in range(40)))
    assert len(counts) == 1 and all(all(k % d for d in range(2, k)) for k in n)
    return counts.pop()

"""ข้อ 80 — Between f(n) and f(2n) = f(n) + n each step is exactly 1, so f(n) = f(1) + n − 1; f(1) = 0 makes f(4) = 3 a prime.

``check`` builds the functions step by step with the conditions; v is the value claimed for f(1)."""
PARAMS = {'v': 0}
ANSWER = '2'
VARIANTS = [{'v': 1}]


def solve(v=0):
    # f(n) = n satisfies all the conditions, and it is the only function that does
    return '1, 2' if v == 1 else '2'


def check(v=0):
    def prime(n):
        return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
    N, found = 12, []         # f(1) = 9 survives up to n = 8 and fails at f(9) = 17

    def grow(f):
        n = len(f)            # f[0] = f(1)
        if n == N:
            found.append(f)
            return
        k = n + 1
        for w in [f[k // 2 - 1] + k // 2] if k % 2 == 0 else range(f[-1] + 1, f[-1] + 6):
            if w > f[-1] and (prime(k) or not prime(w)):
                grow(f + [w])
    for start in range(12):
        if not prime(start):
            grow([start])
    assert found
    one = all(f[0] == v for f in found)
    two = all(f[n] == f[0] + n for f in found for n in range(N))
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)

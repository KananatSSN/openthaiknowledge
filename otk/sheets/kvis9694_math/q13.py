"""ข้อ 3.1.1 — powerful numbers (p | n ⇒ p² | n) from 1 to 40: 1, 4, 8, 9, 16, 25, 27, 32, 36, i.e. 9 (counting 1).

The answer is the count. ``solve`` lists the numbers a²b³ ≤ N (every powerful number has that form); ``check`` factorises each n.
"""

PARAMS = {"N": 40}
ANSWER = 9
VARIANTS = [{"N": 100}, {"N": 10}, {"N": 1000}]
NOTE = "1 is counted as powerful (it has no prime factor), as the transcriber did."


def _factor(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def solve(N=40):
    return len({a * a * b ** 3 for a in range(1, N + 1) for b in range(1, N + 1) if a * a * b ** 3 <= N})


def check(N=40):
    return sum(1 for n in range(1, N + 1) if all(e >= 2 for e in _factor(n).values()))

"""ข้อ 2 — a ring homomorphism keeps sums, products, cubes and 0, but need not send 1 to 1 (x ↦ 0, or x ↦ 3x from Z₂ to Z₆): option (5).

``solve`` reads the definition; ``check`` tests the statements for every ring homomorphism Z_m → Z_n (x ↦ kx with k² ≡ k mod n,
mn-compatible). The answer is the tuple of statements that fail for some homomorphism.
"""

PARAMS = {"m": 2, "n": 6}
ANSWER = (5,)
VARIANTS = [{"m": 3, "n": 6}, {"m": 4, "n": 12}, {"m": 5, "n": 10}]


def solve(m=2, n=6):
    return (5,)


def check(m=2, n=6):
    homs = []
    for k in range(n):
        def f(x, k=k):
            return k * x % n

        R = range(m)
        if all(f((a + b) % m) == (f(a) + f(b)) % n and f(a * b % m) == f(a) * f(b) % n for a in R for b in R):
            homs.append(f)
    stmts = {k: True for k in range(1, 6)}
    for f in homs:
        R = range(m)
        stmts[1] &= all(f(a ** 3 % m) == f(a) ** 3 % n for a in R)
        stmts[2] &= all(f(a * b % m) == f(a) * f(b) % n for a in R for b in R)
        stmts[3] &= all(f((a + b) % m) == (f(a) + f(b)) % n for a in R for b in R)
        stmts[4] &= f(0) == 0
        stmts[5] &= f(1) == 1 % n
    return tuple(k for k, v in stmts.items() if not v)
